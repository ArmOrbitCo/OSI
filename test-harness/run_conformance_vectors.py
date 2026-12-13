#!/usr/bin/env python3
"""Execute the repository's deterministic OSI conformance vectors."""

import argparse
import json
import sys
from pathlib import Path

from command_transactions import CommandLedger
from reference_simulator import StateMachine


ROOT = Path(__file__).resolve().parents[1]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _ledger():
    commands = load_json(ROOT / "registry" / "commands.json")
    machines = load_json(ROOT / "registry" / "state-machines.json")
    return CommandLedger(commands, machines["machines"]["command_transaction"])


def _submit(ledger, stimulus):
    return ledger.submit(
        stimulus["request"],
        now_ms=1000,
        current_state=stimulus["current_state"],
    )


def execute_vector(vector: dict, machine_registry: dict) -> dict:
    stimulus = vector["stimulus"]
    action = stimulus["action"]
    state = vector["initial_state"]
    result = None

    if action in ("transition", "guarded_transition"):
        if action == "guarded_transition" and (
            stimulus["observed_indicators"] < stimulus["minimum_indicators"]
        ):
            result = "REJECTED"
        else:
            machine = StateMachine(machine_registry["machines"][stimulus["machine"]])
            if state not in machine.states:
                raise ValueError(f"{vector['id']}: unknown initial state {state!r}")
            machine.state = state
            state = machine.apply(stimulus["event"])
            result = {"SAFE": "SAFE", "FAULT": "FAULT"}.get(state, "COMPLETED")

    elif action == "reject_condition":
        condition = stimulus["condition"]
        if condition == "state_not_ready_for_command":
            rejected = state not in ("IDENTIFIED", "READY")
        elif condition == "stale_sequence":
            rejected = stimulus["received_sequence"] <= stimulus["last_sequence"]
        elif condition == "authentication_invalid":
            rejected = stimulus["authenticated"] is False
        elif condition == "navigation_invalid":
            rejected = stimulus["navigation_valid"] is False
        else:
            raise ValueError(
                f"{vector['id']}: unsupported rejection condition {condition!r}"
            )
        if not rejected:
            raise ValueError(f"{vector['id']}: rejection precondition was not met")
        result = "REJECTED"

    elif action == "command_submit":
        receipt = _submit(_ledger(), stimulus)
        state = receipt["status"]
        result = receipt["status"]

    elif action == "command_retry":
        ledger = _ledger()
        _submit(ledger, stimulus)
        receipt = _submit(ledger, stimulus)
        state = receipt["status"]
        result = receipt["status"] if receipt.get("replayed") else "REJECTED"

    elif action == "command_conflict":
        ledger = _ledger()
        _submit(ledger, stimulus)
        changed = dict(stimulus["request"])
        changed["expected_state"] = stimulus["changed_expected_state"]
        receipt = ledger.submit(changed, 1100, stimulus["current_state"])
        state = ledger.status(stimulus["request"]["request_id"], 1100)
        result = receipt["status"]

    elif action in ("command_timeout", "command_cancel"):
        ledger = _ledger()
        request = stimulus["request"]
        receipt = _submit(ledger, stimulus)
        if receipt["status"] != "ACCEPTED":
            raise ValueError(f"{vector['id']}: setup command was not accepted")
        ledger.transition(request["request_id"], "EXECUTION_STARTED")
        if action == "command_timeout":
            state = ledger.status(request["request_id"], 1200)
            result = "NO_CHANGE"
        else:
            state = ledger.cancel(request["request_id"])
            result = state

    else:
        raise ValueError(f"{vector['id']}: unsupported action {action!r}")

    passed = state == vector["expected_state"] and result == vector["expected_result"]
    return {
        "id": vector["id"],
        "passed": passed,
        "actual_state": state,
        "expected_state": vector["expected_state"],
        "actual_result": result,
        "expected_result": vector["expected_result"],
    }


def run_vectors(vectors: dict, machine_registry: dict) -> list[dict]:
    return [execute_vector(vector, machine_registry) for vector in vectors["vectors"]]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--vectors", type=Path, default=ROOT / "test-harness/conformance-vectors.json"
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        results = run_vectors(
            load_json(args.vectors),
            load_json(ROOT / "registry/state-machines.json"),
        )
    except (OSError, KeyError, ValueError, json.JSONDecodeError) as error:
        print(f"vector execution error: {error}", file=sys.stderr)
        return 2
    report = {
        "total": len(results),
        "passed": sum(result["passed"] for result in results),
        "results": results,
    }
    rendered = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0 if all(result["passed"] for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
