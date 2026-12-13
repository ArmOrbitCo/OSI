#!/usr/bin/env python3
"""Run deterministic, event-driven OSI demos with synthetic faults and telemetry."""

import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from command_transactions import CommandLedger
from reference_simulator import StateMachine


ROOT = Path(__file__).resolve().parents[1]
SCOPE = (
    "synthetic deterministic reference simulation; not flight software, "
    "physical dynamics, a safety analysis, or operational authorization"
)


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate_scenario(scenario: dict, schema: dict) -> list[str]:
    Draft202012Validator.check_schema(schema)
    return [
        f"{error.json_path}: {error.message}"
        for error in Draft202012Validator(
            schema, format_checker=FormatChecker()
        ).iter_errors(scenario)
    ]


class DemoSimulation:
    def __init__(self, scenario: dict, registry: dict, commands: dict):
        self.scenario = scenario
        self.machines = {
            name: StateMachine(definition)
            for name, definition in registry["machines"].items()
            if name in ("software_interface", "grapple", "electrical_power")
        }
        self.command_ledger = CommandLedger(
            commands, registry["machines"]["command_transaction"]
        )
        self.sim_time_ms = 0
        self.events = []
        self.passed = True

    def _states(self) -> dict:
        return {name: machine.state for name, machine in self.machines.items()}

    def _command_statuses(self) -> dict:
        return {
            request_id: self.command_ledger.status(request_id, self.sim_time_ms)
            for request_id in list(self.command_ledger.records)
        }

    def _record(self, index: int, action: dict, status: str, details: dict, telemetry=None):
        expected = action.get("expected_status")
        action_passed = status != "FAIL" and (expected is None or expected == status)
        if not action_passed:
            self.passed = False
        details["expected_status"] = expected
        details["passed"] = action_passed
        event = {
            "sequence": index,
            "sim_time_ms": self.sim_time_ms,
            "action": action["action"],
            "label": action.get("label", ""),
            "status": status,
            "states": self._states(),
            "details": details,
        }
        if telemetry is not None:
            event["telemetry"] = telemetry
        self.events.append(event)

    def _execute(self, index: int, action: dict):
        self.sim_time_ms += action.get("delay_ms", 0)
        kind = action["action"]
        details = {}
        telemetry = None

        if kind == "transition":
            machine = self.machines[action["machine"]]
            old_state = machine.state
            observed = action.get("observed_indicators")
            minimum = action.get("minimum_indicators")
            if minimum is not None and (observed is None or observed < minimum):
                status = "REJECTED"
                details = {
                    "machine": action["machine"],
                    "event": action["event"],
                    "reason": "insufficient_independent_indicators",
                    "observed_indicators": observed,
                    "minimum_indicators": minimum,
                    "state_before": old_state,
                    "state_after": old_state,
                }
            else:
                try:
                    new_state = machine.apply(action["event"])
                    status = {"SAFE": "SAFE", "FAULT": "FAULT"}.get(
                        new_state, "COMPLETED"
                    )
                    details = {
                        "machine": action["machine"],
                        "event": action["event"],
                        "state_before": old_state,
                        "state_after": new_state,
                    }
                except ValueError as error:
                    status = "REJECTED"
                    details = {
                        "machine": action["machine"],
                        "event": action["event"],
                        "reason": str(error),
                        "state_before": old_state,
                        "state_after": old_state,
                    }

        elif kind == "command":
            request = action["request"]
            if not action["deliver_request"]:
                status = "TIMEOUT"
                receiver_status = "UNKNOWN"
                details = {
                    "request_id": request["request_id"],
                    "request_delivered": False,
                    "response_delivered": False,
                    "receiver_status": receiver_status,
                    "physical_execution": "NOT_SIMULATED",
                }
            else:
                receipt = self.command_ledger.submit(
                    request,
                    now_ms=self.sim_time_ms,
                    current_state=action["current_state"],
                )
                receiver_status = receipt["status"]
                response_delivered = action.get("deliver_response", True)
                status = receiver_status if response_delivered else "TIMEOUT"
                details = {
                    "request_id": request["request_id"],
                    "request_delivered": True,
                    "response_delivered": response_delivered,
                    "receiver_status": receiver_status,
                    "replayed": receipt.get("replayed", False),
                    "failure_code": receipt.get("failure_code"),
                    "physical_execution": "NOT_SIMULATED",
                }

        elif kind == "command_transition":
            try:
                status = self.command_ledger.transition(
                    action["request_id"], action["event"]
                )
            except (KeyError, ValueError) as error:
                status = "REJECTED"
                details["reason"] = str(error)
            details.update(
                request_id=action["request_id"],
                event=action["event"],
            )

        elif kind == "cancel":
            status = self.command_ledger.cancel(action["request_id"])
            details = {"request_id": action["request_id"]}

        elif kind == "telemetry":
            status = "RECORDED"
            telemetry = {
                "parameter_id": action["parameter_id"],
                "value": action["value"],
                "unit": action["unit"],
                "quality": action["quality"],
                "source": "synthetic-demo-sensor",
                "sequence": index,
                "configuration_id": self.scenario["scenario_id"],
                "sample_time_ms": self.sim_time_ms,
                "time_quality": "SIMULATED",
            }
            details = {"telemetry_recorded": True}

        elif kind == "assert_state":
            actual = self.machines[action["machine"]].state
            status = "PASS" if actual == action["state"] else "FAIL"
            details = {
                "machine": action["machine"],
                "expected": action["state"],
                "actual": actual,
            }

        elif kind == "assert_command":
            actual = self.command_ledger.status(
                action["request_id"], self.sim_time_ms
            )
            status = "PASS" if actual == action["status"] else "FAIL"
            details = {
                "request_id": action["request_id"],
                "expected": action["status"],
                "actual": actual,
            }

        else:
            raise ValueError(f"unsupported simulation action {kind!r}")

        self._record(index, action, status, details, telemetry)

    def run(self) -> dict:
        for index, action in enumerate(self.scenario["actions"], start=1):
            self._execute(index, action)

        final_states = self._states()
        final_commands = self._command_statuses()
        final_checks = []
        for name, expected in self.scenario["expected_final_states"].items():
            actual = final_states.get(name, "UNKNOWN")
            passed = actual == expected
            final_checks.append(
                {"name": f"state:{name}", "expected": expected, "actual": actual, "passed": passed}
            )
            self.passed &= passed
        for request_id, expected in self.scenario.get("expected_commands", {}).items():
            actual = final_commands.get(request_id, "UNKNOWN")
            passed = actual == expected
            final_checks.append(
                {
                    "name": f"command:{request_id}",
                    "expected": expected,
                    "actual": actual,
                    "passed": passed,
                }
            )
            self.passed &= passed

        return {
            "scenario_id": self.scenario["scenario_id"],
            "osi_edition": self.scenario["osi_edition"],
            "passed": bool(self.passed),
            "scope": SCOPE,
            "events": self.events,
            "final_checks": final_checks,
            "final_states": final_states,
            "command_statuses": final_commands,
        }


def run_scenario(scenario: dict, registry: dict, commands: dict) -> dict:
    return DemoSimulation(scenario, registry, commands).run()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", help="scenario ID, or 'list'")
    parser.add_argument(
        "--scenarios", type=Path, default=ROOT / "test-harness/demo-scenarios.json"
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="write the JSON report to this path instead of stdout",
    )
    args = parser.parse_args()
    try:
        scenario_file = load_json(args.scenarios)
        schema = load_json(ROOT / "schemas/osi-demo-scenario.schema.json")
        if args.scenario == "list":
            print("\n".join(
                f"{entry['scenario_id']}: {entry['description']}"
                for entry in scenario_file["scenarios"]
            ))
            return 0
        candidates = [
            entry
            for entry in scenario_file["scenarios"]
            if entry["scenario_id"] == args.scenario
        ]
        if len(candidates) != 1:
            raise ValueError(f"unknown or duplicate scenario ID {args.scenario!r}")
        scenario = candidates[0]
        errors = validate_scenario(scenario, schema)
        if errors:
            raise ValueError("; ".join(errors))
        report = run_scenario(
            scenario,
            load_json(ROOT / "registry/state-machines.json"),
            load_json(ROOT / "registry/commands.json"),
        )
        report_schema = load_json(ROOT / "schemas/osi-simulation-report.schema.json")
        report_errors = [
            error.message
            for error in Draft202012Validator(report_schema).iter_errors(report)
        ]
        if report_errors:
            raise ValueError("invalid simulation report: " + "; ".join(report_errors))
    except (OSError, KeyError, ValueError, json.JSONDecodeError) as error:
        print(f"simulation error: {error}", file=sys.stderr)
        return 2

    rendered = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
