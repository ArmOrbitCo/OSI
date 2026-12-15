import json
import os
import platform
import re
import selectors
import shutil
import socket
import ssl
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reference_simulator import StateMachine, run_scenario  # noqa: E402
from tcp_framing import FrameDecoder, FrameError, encode_record  # noqa: E402
from validate_compatibility import compatible_revision, validate  # noqa: E402
from validate_osi import load_json as load_validated_json  # noqa: E402
from check_markdown_links import check_links  # noqa: E402
from command_transactions import CommandLedger  # noqa: E402
from validate_icd import validate as validate_icd  # noqa: E402
from run_conformance_vectors import run_vectors  # noqa: E402
from reference_exchange import (  # noqa: E402
    run_reference_exchange,
    select_compatible_profiles,
)
from demo_simulator import run_scenario as run_demo_scenario  # noqa: E402
from demo_simulator import validate_scenario  # noqa: E402
from render_simulation import render  # noqa: E402


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def schema_validator(name: str):
    schema = load_json(ROOT / "schemas" / name)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


class SchemaTests(unittest.TestCase):
    def test_local_markdown_links_resolve(self):
        self.assertEqual(check_links(), [])

    def test_validator_rejects_duplicate_json_members(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.json"
            path.write_text('{"value":1,"value":2}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate JSON member"):
                load_validated_json(path)

    def test_examples_validate(self):
        pairs = [
            ("osi-message.schema.json", "osi-hello.json"),
            ("osi-capability-record.schema.json", "osi-capability-record.json"),
            ("osi-grapple-record.schema.json", "osi-grapple-record.json"),
            (
                "osi-electrical-core-record.schema.json",
                "osi-electrical-core-record.json",
            ),
            ("osi-conformance-record.schema.json", "osi-conformance-record.json"),
            ("osi-core-manifest.schema.json", "osi-core-manifest.json"),
            (
                "osi-interface-control-record.schema.json",
                "osi-interface-control-record.json",
            ),
            ("osi-certificate.schema.json", "osi-certificate.json"),
            ("osi-release-manifest.schema.json", "osi-release-manifest.json"),
            ("osi-command-ack.schema.json", "osi-command-ack.json"),
        ]
        for schema_name, example_name in pairs:
            with self.subTest(example=example_name):
                record = load_json(ROOT / "examples" / example_name)
                self.assertEqual(
                    list(schema_validator(schema_name).iter_errors(record)), []
                )

    def test_discovery_requires_versioned_profiles_and_consistent_ack(self):
        validator = schema_validator("osi-message.schema.json")
        hello = load_json(ROOT / "examples" / "osi-hello.json")
        hello["payload"]["profiles"][0].pop("revision")
        self.assertTrue(list(validator.iter_errors(hello)))

        examples = load_json(ROOT / "examples" / "osi-message-examples.json")
        accepted = next(
            message
            for message in examples["messages"]
            if message["type"] == "HELLO_ACK"
        )
        self.assertEqual(list(validator.iter_errors(accepted)), [])

        missing_base = json.loads(json.dumps(accepted))
        missing_base["payload"]["selected_profiles"] = [
            profile
            for profile in missing_base["payload"]["selected_profiles"]
            if profile["id"] != "OSI-SW-1"
        ]
        self.assertTrue(list(validator.iter_errors(missing_base)))

        rejected = json.loads(json.dumps(accepted))
        rejected["payload"]["accepted"] = False
        rejected["payload"]["rejection_reason"] = "No compatible profile set"
        rejected["payload"]["selected_profiles"] = []
        rejected["session_id"] = "NONE"
        self.assertEqual(list(validator.iter_errors(rejected)), [])

        rejected["payload"]["selected_profiles"] = accepted["payload"][
            "selected_profiles"
        ]
        self.assertTrue(list(validator.iter_errors(rejected)))

    def test_each_registered_message_type_has_a_valid_example(self):
        examples = load_json(ROOT / "examples" / "osi-message-examples.json")
        validator = schema_validator("osi-message.schema.json")
        registry = load_json(ROOT / "registry" / "message-types.json")
        self.assertEqual(
            {message["type"] for message in examples["messages"]},
            {message["type"] for message in registry["messages"]},
        )
        for message in examples["messages"]:
            with self.subTest(message_type=message["type"]):
                self.assertEqual(list(validator.iter_errors(message)), [])
        for message_type in (
            "COMMAND_CANCEL",
            "COMMAND_STATUS_REQUEST",
            "COMMAND_STATUS_REPORT",
        ):
            self.assertIn(
                message_type, {message["type"] for message in examples["messages"]}
            )

    def test_conformance_vectors_execute_with_expected_results(self):
        vectors = load_json(ROOT / "test-harness" / "conformance-vectors.json")
        machines = load_json(ROOT / "registry" / "state-machines.json")
        results = run_vectors(vectors, machines)
        self.assertTrue(all(result["passed"] for result in results), results)

    def test_reference_exchange_negotiates_and_accepts_a_command(self):
        result = run_reference_exchange()
        self.assertEqual(result["command_status"], "ACCEPTED")
        self.assertEqual(
            [message["type"] for message in result["messages"]],
            ["HELLO", "HELLO_ACK", "COMMAND", "COMMAND_ACK"],
        )
        selected = {
            profile["id"]: profile["revision"]
            for profile in result["messages"][1]["payload"]["selected_profiles"]
        }
        self.assertIn("OSI-SW-CMD-1", selected)
        self.assertEqual(selected["OSI-SW-CMD-1"], "0.10.0")
        self.assertEqual(result["messages"][1]["payload"]["maximum_record_body"], 65536)
        self.assertTrue(
            {
                "OSI-SW-1",
                "OSI-ID-1",
                "OSI-TIME-1",
                "OSI-SEC-1",
                "OSI-VV-1",
            }
            <= set(selected)
        )

    def test_profile_negotiation_requires_exact_revision_pairs(self):
        local = [
            {"id": "OSI-SW-1", "revision": "0.10.0"},
            {"id": "OSI-ID-1", "revision": "0.10.0"},
        ]
        remote = [
            {"id": "OSI-SW-1", "revision": "0.10.0"},
            {"id": "OSI-ID-1", "revision": "0.9.0"},
        ]
        selected = select_compatible_profiles(
            local,
            remote,
            {"OSI-SW-1": {"OSI-ID-1"}},
        )
        self.assertEqual(selected, [])
        with self.assertRaisesRegex(ValueError, "duplicate profile identifier"):
            select_compatible_profiles(
                local,
                [*remote, {"id": "OSI-ID-1", "revision": "0.9.0"}],
                {},
            )

    def test_demo_scenarios_pass_and_reports_render_as_html(self):
        suite = load_json(ROOT / "test-harness" / "demo-scenarios.json")
        scenario_schema = load_json(ROOT / "schemas" / "osi-demo-scenario.schema.json")
        report_schema = load_json(ROOT / "schemas" / "osi-simulation-report.schema.json")
        registry = load_json(ROOT / "registry" / "state-machines.json")
        commands = load_json(ROOT / "registry" / "commands.json")
        for scenario in suite["scenarios"]:
            with self.subTest(scenario=scenario["scenario_id"]):
                self.assertEqual(validate_scenario(scenario, scenario_schema), [])
                report = run_demo_scenario(scenario, registry, commands)
                self.assertTrue(report["passed"], report["final_checks"])
                self.assertEqual(
                    list(schema_validator("osi-simulation-report.schema.json").iter_errors(report)),
                    [],
                )
                page = render(report)
                self.assertIn(scenario["scenario_id"], page)
                self.assertIn("synthetic deterministic reference simulation", page)

    def test_demo_simulator_surfaces_failed_final_expectation(self):
        scenario = load_json(ROOT / "test-harness" / "demo-scenarios.json")["scenarios"][0]
        scenario["expected_final_states"]["grapple"] = "LOCKED"
        report = run_demo_scenario(
            scenario,
            load_json(ROOT / "registry" / "state-machines.json"),
            load_json(ROOT / "registry" / "commands.json"),
        )
        self.assertFalse(report["passed"])
        self.assertTrue(any(not check["passed"] for check in report["final_checks"]))

    def test_simulation_html_escapes_scenario_labels(self):
        scenario = load_json(ROOT / "test-harness" / "demo-scenarios.json")["scenarios"][0]
        scenario["actions"][0]["label"] = "<script>alert(1)</script>"
        report = run_demo_scenario(
            scenario,
            load_json(ROOT / "registry" / "state-machines.json"),
            load_json(ROOT / "registry" / "commands.json"),
        )
        page = render(report)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", page)
        self.assertNotIn("<script>alert(1)</script>", page)

    def test_message_payloads_reject_missing_required_fields(self):
        validator = schema_validator("osi-message.schema.json")
        message = load_json(ROOT / "examples" / "osi-message-examples.json")["messages"][0]
        message["type"] = "COMMAND_STATUS_REQUEST"
        self.assertTrue(list(validator.iter_errors(message)))

    def test_message_rejects_bad_timestamp_and_unknown_root_fields(self):
        message = load_json(ROOT / "examples" / "osi-hello.json")
        message["timestamp"] = "not-a-timestamp"
        message["unregistered"] = True
        errors = list(
            schema_validator("osi-message.schema.json").iter_errors(message)
        )
        self.assertGreaterEqual(len(errors), 2)

    def test_grapple_record_rejects_tbd_references(self):
        record = load_json(ROOT / "examples" / "osi-grapple-record.json")
        record["load_envelopes"] = "TBD"
        errors = list(
            schema_validator("osi-grapple-record.schema.json").iter_errors(record)
        )
        self.assertTrue(errors)

    def test_conformance_record_cannot_claim_certification(self):
        record = load_json(ROOT / "examples" / "osi-conformance-record.json")
        record["certification_claim"] = True
        errors = list(
            schema_validator("osi-conformance-record.schema.json").iter_errors(record)
        )
        self.assertTrue(errors)

    def test_core_manifest_allows_a_mission_selected_non_reference_binding(self):
        manifest = load_json(ROOT / "examples" / "osi-core-manifest.json")
        manifest["profiles"].remove("OSI-ETH-TCP-1")
        manifest["selected_transport_binding"] = "MISSION-TRANSPORT-ICD-004"
        validator = schema_validator("osi-core-manifest.schema.json")
        self.assertEqual(list(validator.iter_errors(manifest)), [])

        manifest["selected_transport_binding"] = "OSI-ETH-TCP-1"
        self.assertTrue(list(validator.iter_errors(manifest)))

    def test_enterprise_interface_record_and_conformance_vectors_validate(self):
        icd = {
            "osi_edition": "0.10.0",
            "icd_id": "example/icd/1",
            "revision": "A",
            "effective_date": "2026-12-13",
            "profiles": ["OSI-ID-1"],
            "responsible_authority": "example-mission-authority",
            "identity": {
                "endpoint_id": "example/mission-a/service",
                "issuer": "example-identity-authority",
                "capability_record": "example-capabilities",
            },
        }
        self.assertEqual(
            list(schema_validator("osi-interface-control-record.schema.json").iter_errors(icd)),
            [],
        )
        example_icd = load_json(ROOT / "examples" / "osi-interface-control-record.json")
        self.assertEqual(
            list(schema_validator("osi-interface-control-record.schema.json").iter_errors(example_icd)),
            [],
        )
        profiles = load_json(ROOT / "registry" / "profiles.json")
        self.assertEqual(
            validate_icd(
                example_icd,
                load_json(ROOT / "schemas" / "osi-interface-control-record.schema.json"),
                profiles,
            ),
            [],
        )
        bad_limits = load_json(ROOT / "examples" / "osi-interface-control-record.json")
        bad_limits["quantitative_limits"][0]["nominal"] = 2.0
        bad_limits["quantitative_limits"][0]["applies_to_profiles"] = ["OSI-LIFE-1"]
        limit_errors = validate_icd(
            bad_limits,
            load_json(ROOT / "schemas" / "osi-interface-control-record.schema.json"),
            profiles,
        )
        self.assertTrue(any("nominal exceeds maximum" in error for error in limit_errors))
        self.assertTrue(any("undeclared profile" in error for error in limit_errors))
        incomplete = dict(example_icd, profiles=["OSI-OPS-1"])
        self.assertTrue(
            validate_icd(
                incomplete,
                load_json(ROOT / "schemas" / "osi-interface-control-record.schema.json"),
                profiles,
            )
        )
        vectors = load_json(ROOT / "test-harness" / "conformance-vectors.json")
        self.assertEqual(
            list(schema_validator("osi-conformance-vector.schema.json").iter_errors(vectors)),
            [],
        )

    def test_command_ack_requires_failure_code_on_failed_status(self):
        ack = load_json(ROOT / "examples" / "osi-command-ack.json")
        validator = schema_validator("osi-command-ack.schema.json")
        self.assertEqual(list(validator.iter_errors(ack)), [])
        for status in ("FAILED", "REJECTED", "EXPIRED"):
            ack["status"] = status
            self.assertTrue(list(validator.iter_errors(ack)))


class RegistryTests(unittest.TestCase):
    def test_profile_registry_dependencies_resolve(self):
        registry = load_json(ROOT / "registry" / "profiles.json")
        profiles = {profile["id"]: profile for profile in registry["profiles"]}
        self.assertEqual(len(profiles), len(registry["profiles"]))
        for profile in profiles.values():
            for dependency in profile["dependencies"]:
                self.assertIn(dependency, profiles)
        self.assertIn("OSI-CORE-1", profiles)
        self.assertEqual(profiles["OSI-CORE-1"]["kind"], "integrated-service")

        visiting = set()
        visited = set()

        def visit(profile_id):
            if profile_id in visiting:
                self.fail(f"profile dependency cycle includes {profile_id}")
            if profile_id in visited:
                return
            visiting.add(profile_id)
            for dependency in profiles[profile_id]["dependencies"]:
                visit(dependency)
            visiting.remove(profile_id)
            visited.add(profile_id)

        for profile_id in profiles:
            visit(profile_id)

    def test_message_and_fault_registry_ids_are_unique(self):
        messages = load_json(ROOT / "registry" / "message-types.json")["messages"]
        faults = load_json(ROOT / "registry" / "fault-codes.json")["codes"]
        self.assertEqual(len({entry["type"] for entry in messages}), len(messages))
        self.assertEqual(len({entry["code"] for entry in faults}), len(faults))
        registered_faults = {entry["code"] for entry in faults}
        command_codes = {
            "INVALID_REQUEST_ID",
            "UNKNOWN_OPERATION",
            "REQUEST_ID_CONFLICT",
            "COMMAND_EXPIRED",
            "STATE_PRECONDITION_FAILED",
            "COMMAND_CANCELLATION_UNSUPPORTED",
            "INVALID_COMMAND_PAYLOAD",
        }
        self.assertTrue(command_codes <= registered_faults)

    def test_command_registry_definitions_are_schema_valid(self):
        commands = load_json(ROOT / "registry" / "commands.json")
        command_validator = schema_validator("osi-command.schema.json")
        Draft202012Validator.check_schema(command_validator.schema)
        for command in commands["commands"]:
            Draft202012Validator.check_schema(command["payload_schema"])
            record = dict(command)
            record["osi_edition"] = commands["osi_edition"]
            errors = list(
                command_validator.iter_errors(record)
            )
            self.assertEqual(errors, [])
        operations = [entry["operation"] for entry in commands["commands"]]
        self.assertEqual(len(operations), len(set(operations)))

    def test_enterprise_profile_ids_are_registered(self):
        registry = load_json(ROOT / "registry" / "profiles.json")
        profiles = {profile["id"]: profile for profile in registry["profiles"]}
        for profile_id in (
            "OSI-COMPAT-1",
            "OSI-LIFE-1",
            "OSI-SEC-HARD-1",
            "OSI-SRV-REFUEL-1",
            "OSI-SRV-PAYLOAD-1",
            "OSI-SRV-INSPECT-1",
            "OSI-SRV-MANIP-1",
            "OSI-GOV-1",
            "OSI-CONF-1",
            "OSI-REL-1",
            "OSI-ASSURE-1",
            "OSI-COMPLY-1",
            "OSI-ENTERPRISE-1",
            "OSI-ECO-1",
            "OSI-SW-CMD-1",
        ):
            self.assertIn(profile_id, profiles)
            self.assertEqual(profiles[profile_id]["revision"], "0.10.0")

    def test_state_machine_registry_transitions_are_well_formed(self):
        registry = load_json(ROOT / "registry" / "state-machines.json")
        for definition in registry["machines"].values():
            states = set(definition["states"])
            self.assertIn(definition["initial"], states)
            keys = set()
            for transition in definition["transitions"]:
                self.assertIn(transition["from"], states)
                self.assertIn(transition["to"], states)
                key = (transition["from"], transition["event"])
                self.assertNotIn(key, keys)
                keys.add(key)
        command = registry["machines"]["command_transaction"]
        self.assertIn("COMPLETED", command["terminal"])
        self.assertIn(
            {"from": "EXECUTING", "event": "CANCELLATION_REQUESTED", "to": "CANCEL_PENDING"},
            command["transitions"],
        )

    def test_command_ledger_deduplicates_retries_and_rejects_reuse(self):
        commands = load_json(ROOT / "registry" / "commands.json")
        machines = load_json(ROOT / "registry" / "state-machines.json")
        ledger = CommandLedger(commands, machines["machines"]["command_transaction"])
        request = {
            "request_id": "capture-1",
            "operation": "BEGIN_CAPTURE",
            "expected_state": "READY",
            "expires_at_ms": 10000,
            "authorization_context": "mission/capture",
            "parameters": {"capture_profile": "profile-A"},
        }
        self.assertEqual(ledger.submit(request, 1000, "READY")["status"], "ACCEPTED")
        self.assertEqual(
            ledger.submit(request, 1100, "READY"),
            {"status": "ACCEPTED", "replayed": True},
        )
        altered = dict(request, parameters={"capture_profile": "profile-B"})
        conflict = ledger.submit(altered, 1200, "READY")
        self.assertEqual(conflict["failure_code"], "REQUEST_ID_CONFLICT")
        self.assertEqual(ledger.status("capture-1", 1200), "ACCEPTED")
        self.assertEqual(ledger.status("capture-1", 301000), "UNKNOWN")

    def test_command_ledger_expiry_and_cancel_pending_are_explicit(self):
        commands = load_json(ROOT / "registry" / "commands.json")
        machines = load_json(ROOT / "registry" / "state-machines.json")
        ledger = CommandLedger(commands, machines["machines"]["command_transaction"])
        expired = {
            "request_id": "expired-1",
            "operation": "REQUEST_READY",
            "expected_state": "IDENTIFIED",
            "expires_at_ms": 1000,
            "parameters": {},
        }
        expired_result = ledger.submit(expired, 1000, "IDENTIFIED")
        self.assertEqual(expired_result["status"], "EXPIRED")
        self.assertEqual(expired_result["failure_code"], "COMMAND_EXPIRED")

        power = {
            "request_id": "power-1",
            "operation": "ENABLE_POWER",
            "expected_state": "STANDBY",
            "expires_at_ms": 10000,
            "parameters": {"maximum_current_a": 1.0},
        }
        self.assertEqual(ledger.submit(power, 1000, "STANDBY")["status"], "ACCEPTED")
        self.assertEqual(ledger.transition("power-1", "EXECUTION_STARTED"), "EXECUTING")
        self.assertEqual(ledger.cancel("power-1"), "CANCEL_PENDING")
        self.assertEqual(
            ledger.transition("power-1", "SAFE_CANCELLATION_CONFIRMED"),
            "CANCELLED",
        )
        with self.assertRaises(ValueError):
            ledger.transition("power-1", "EXECUTION_COMPLETED")
        self.assertEqual(ledger.status("power-1", 1500), "CANCELLED")

    def test_command_ledger_rejects_invalid_payload_before_acceptance(self):
        commands = load_json(ROOT / "registry" / "commands.json")
        machines = load_json(ROOT / "registry" / "state-machines.json")
        ledger = CommandLedger(commands, machines["machines"]["command_transaction"])
        request = {
            "request_id": "capture-invalid",
            "operation": "BEGIN_CAPTURE",
            "expected_state": "READY",
            "expires_at_ms": 10000,
            "parameters": {},
        }
        result = ledger.submit(request, 1000, "READY")
        self.assertEqual(result["failure_code"], "INVALID_COMMAND_PAYLOAD")
        self.assertEqual(ledger.status("capture-invalid", 1000), "REJECTED")

    def test_request_ready_accepts_each_registered_source_state(self):
        commands = load_json(ROOT / "registry" / "commands.json")
        machines = load_json(ROOT / "registry" / "state-machines.json")
        ledger = CommandLedger(commands, machines["machines"]["command_transaction"])
        for state in ("IDENTIFIED", "READY"):
            request = {
                "request_id": f"ready-{state.lower()}",
                "operation": "REQUEST_READY",
                "expected_state": state,
                "expires_at_ms": 10000,
                "parameters": {},
            }
            with self.subTest(state=state):
                self.assertEqual(
                    ledger.submit(request, 1000, state)["status"],
                    "ACCEPTED",
                )

    def test_requirement_matrix_matches_defined_requirements(self):
        requirement_sources = {}
        for path in (ROOT / "specification").rglob("*.md"):
            if path.name == "requirements.md":
                continue
            for requirement_id in re.findall(
                r"^- `(OSI-[A-Z]+-\d{3})`:",
                path.read_text(encoding="utf-8"),
                re.M,
            ):
                requirement_sources.setdefault(requirement_id, 0)
                requirement_sources[requirement_id] += 1
        matrix_text = (ROOT / "specification" / "requirements.md").read_text(
            encoding="utf-8"
        )
        matrix_rows = re.findall(
            r"^\| `(OSI-[A-Z]+-\d{3})` \| \[[^]]+\]\([^)]+\) \| ([IADT, ]+) \|$",
            matrix_text,
            re.M,
        )
        matrix_ids = [requirement_id for requirement_id, _ in matrix_rows]
        self.assertEqual(set(requirement_sources), set(matrix_ids))
        self.assertEqual(len(matrix_ids), len(set(matrix_ids)))
        self.assertTrue(all(count == 1 for count in requirement_sources.values()))
        self.assertTrue(
            all(
                set(methods.replace(" ", "").split(",")) <= set("IADT")
                for _, methods in matrix_rows
            )
        )

    def test_requirement_registry_is_current_and_normative_terms_are_uppercase(self):
        result = subprocess.run(
            [
                sys.executable,
                str(ROOT / "test-harness/build_requirement_registry.py"),
                "--check",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        registry = load_json(ROOT / "specification/requirements-registry.json")
        errors = list(
            schema_validator("osi-requirement-registry.schema.json").iter_errors(
                registry
            )
        )
        self.assertEqual(errors, [])
        requirement_ids = [entry["id"] for entry in registry["requirements"]]
        self.assertEqual(len(requirement_ids), len(set(requirement_ids)))
        self.assertGreater(len(requirement_ids), 1000)

    def test_requirement_coverage_report_is_current_and_not_misclassified(self):
        result = subprocess.run(
            [
                sys.executable,
                str(ROOT / "test-harness/build_requirement_coverage.py"),
                "--check",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        coverage = load_json(ROOT / "specification/requirement-coverage.json")
        self.assertEqual(
            list(
                schema_validator("osi-requirement-coverage.schema.json").iter_errors(
                    coverage
                )
            ),
            [],
        )
        self.assertIn("not show that the requirement is fully verified", coverage["coverage_note"])
        entries = coverage["requirements"]
        self.assertEqual(
            coverage["summary"]["total_requirements"],
            len(entries),
        )
        self.assertEqual(
            coverage["summary"]["no_registered_case_mapped"],
            sum(entry["mapping_status"] == "NO_CASE_MAPPED" for entry in entries),
        )
        self.assertTrue(
            any(entry["mapping_status"] == "NO_CASE_MAPPED" for entry in entries)
        )

    def test_verification_procedure_catalog_is_current_and_only_planned(self):
        result = subprocess.run(
            [
                sys.executable,
                str(ROOT / "test-harness/build_verification_procedures.py"),
                "--check",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        catalog = load_json(
            ROOT / "specification/verification/procedure-catalog.json"
        )
        self.assertEqual(
            list(
                schema_validator(
                    "osi-verification-procedure-catalog.schema.json"
                ).iter_errors(catalog)
            ),
            [],
        )
        requirements = load_json(
            ROOT / "specification/requirements-registry.json"
        )["requirements"]
        procedures = catalog["procedures"]
        self.assertGreater(len(procedures), 1000)
        self.assertEqual(len(procedures), len(requirements))
        self.assertEqual(
            {procedure["requirement_id"] for procedure in procedures},
            {requirement["id"] for requirement in requirements},
        )
        self.assertEqual(
            len({procedure["procedure_id"] for procedure in procedures}),
            len(procedures),
        )
        self.assertTrue(
            all(
                procedure["status"] == "PLANNED"
                and procedure["execution_readiness"] == "NOT_READY"
                for procedure in procedures
            )
        )
        self.assertIn("not executable test", catalog["notice"])

    def test_network_interoperability_cases_are_schema_valid_and_traceable(self):
        suite = load_json(
            ROOT / "test-harness/network-interoperability-cases.json"
        )
        self.assertEqual(
            list(
                schema_validator(
                    "osi-network-interoperability-cases.schema.json"
                ).iter_errors(suite)
            ),
            [],
        )
        registry = load_json(ROOT / "specification/requirements-registry.json")
        requirement_ids = {requirement["id"] for requirement in registry["requirements"]}
        case_ids = [case["id"] for case in suite["cases"]]
        self.assertEqual(len(case_ids), len(set(case_ids)))
        for case in suite["cases"]:
            with self.subTest(case=case["id"]):
                self.assertTrue(set(case["requirement_ids"]) <= requirement_ids)


@unittest.skipUnless(shutil.which("go") and shutil.which("openssl"), "Go and OpenSSL are required")
class NetworkInteropTests(unittest.TestCase):
    def _run_openssl(self, *arguments):
        subprocess.run(
            ["openssl", *arguments],
            check=True,
            capture_output=True,
            text=True,
        )

    def _make_identity(
        self,
        directory: Path,
        name: str,
        subject: str,
        san: str,
        usage: str,
        ca_name: str = "ca",
    ):
        key = directory / f"{name}.key"
        request = directory / f"{name}.csr"
        certificate = directory / f"{name}.pem"
        extensions = directory / f"{name}.ext"
        extensions.write_text(
            f"subjectAltName={san}\nextendedKeyUsage={usage}\n"
            "keyUsage=digitalSignature,keyEncipherment\n",
            encoding="utf-8",
        )
        self._run_openssl(
            "req", "-new", "-newkey", "rsa:2048", "-nodes",
            "-keyout", str(key), "-out", str(request), "-subj", subject,
        )
        self._run_openssl(
            "x509", "-req", "-in", str(request), "-CA", str(directory / f"{ca_name}.pem"),
            "-CAkey", str(directory / f"{ca_name}.key"), "-CAcreateserial", "-out",
            str(certificate), "-days", "1", "-sha256", "-extfile", str(extensions),
        )
        return certificate, key

    def _make_ca(self, directory: Path, name: str):
        self._run_openssl(
            "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "1",
            "-keyout", str(directory / f"{name}.key"),
            "-out", str(directory / f"{name}.pem"),
            "-subj", f"/CN=OSI-{name}-test-CA",
        )

    def _start_server(self, directory: Path):
        process = subprocess.Popen(
            [
                "go", "run", ".", "--listen", "127.0.0.1:0",
                "--cert", str(directory / "server.pem"),
                "--key", str(directory / "server.key"),
                "--client-ca", str(directory / "ca.pem"),
            ],
            cwd=ROOT / "test-harness/reference/go-server",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        selector = selectors.DefaultSelector()
        selector.register(process.stdout, selectors.EVENT_READ)
        try:
            if not selector.select(timeout=60):
                process.kill()
                raise TimeoutError("Go reference server did not start")
            ready = process.stdout.readline().strip()
        finally:
            selector.close()
        if not ready.startswith("READY 127.0.0.1:"):
            process.kill()
            _, stderr = process.communicate()
            self.fail(f"Go reference server failed to start: {ready}\n{stderr}")
        return process, int(ready.rsplit(":", 1)[1])

    def _run_client(
        self,
        directory: Path,
        port: int,
        ca: Path,
        client_cert: Path | None = None,
        client_key: Path | None = None,
        state_sequence: int = 2,
    ):
        client_cert = client_cert or directory / "client.pem"
        client_key = client_key or directory / "client.key"
        return subprocess.run(
            [
                sys.executable, str(ROOT / "test-harness/demo_network_client.py"),
                "--port", str(port), "--ca", str(ca),
                "--client-cert", str(client_cert),
                "--client-key", str(client_key),
                "--state-sequence", str(state_sequence),
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=15,
        )

    def _send_pre_session_command(self, directory: Path, port: int):
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.minimum_version = ssl.TLSVersion.TLSv1_3
        context.maximum_version = ssl.TLSVersion.TLSv1_3
        context.load_verify_locations(cafile=str(directory / "ca.pem"))
        context.load_cert_chain(
            certfile=str(directory / "client.pem"),
            keyfile=str(directory / "client.key"),
        )
        command = {
            "osi_version": "0.10.0",
            "profile": "OSI-SW-1",
            "message_id": "premature-command",
            "timestamp": "2026-12-13T10:00:00Z",
            "source": "example/client-01/service",
            "destination": "example/target-01/service",
            "type": "COMMAND",
            "sequence": 1,
            "session_id": "NONE",
            "payload": {
                "request_id": "premature-command-001",
                "operation": "REQUEST_READY",
                "expected_state": "IDENTIFIED",
                "authorization_context": "example/operator",
                "expires_at": "2030-01-01T00:00:00Z",
                "parameters": {},
            },
        }
        self.assertEqual(
            list(schema_validator("osi-message.schema.json").iter_errors(command)),
            [],
        )
        with socket.create_connection(("127.0.0.1", port), timeout=5) as raw:
            with context.wrap_socket(raw, server_hostname="server.demo.test") as connection:
                connection.sendall(encode_record(command))
                try:
                    self.assertEqual(connection.recv(1), b"")
                except ssl.SSLError:
                    pass

    def _send_hello_with_profile_revision_mismatch(self, directory: Path, port: int):
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.minimum_version = ssl.TLSVersion.TLSv1_3
        context.maximum_version = ssl.TLSVersion.TLSv1_3
        context.load_verify_locations(cafile=str(directory / "ca.pem"))
        context.load_cert_chain(
            certfile=str(directory / "client.pem"),
            keyfile=str(directory / "client.key"),
        )
        hello = {
            "osi_version": "0.10.0",
            "profile": "OSI-SW-1",
            "message_id": "profile-revision-mismatch",
            "timestamp": "2026-12-13T10:00:00Z",
            "source": "example/client-01/service",
            "destination": "example/target-01/service",
            "type": "HELLO",
            "sequence": 1,
            "session_id": "NONE",
            "payload": {
                "authority_id": "example",
                "vehicle_id": "client-01",
                "endpoint_id": "service",
                "profiles": [
                    {"id": "OSI-SW-1", "revision": "0.10.0"},
                    {"id": "OSI-ID-1", "revision": "0.9.0"},
                    {"id": "OSI-DATA-1", "revision": "0.10.0"},
                    {"id": "OSI-TIME-1", "revision": "0.10.0"},
                    {"id": "OSI-SEC-1", "revision": "0.10.0"},
                ],
            },
        }
        self.assertEqual(
            list(schema_validator("osi-message.schema.json").iter_errors(hello)),
            [],
        )
        with socket.create_connection(("127.0.0.1", port), timeout=5) as raw:
            with context.wrap_socket(raw, server_hostname="server.demo.test") as connection:
                connection.sendall(encode_record(hello))
                decoder = FrameDecoder()
                while True:
                    chunk = connection.recv(4096)
                    if not chunk:
                        decoder.finish()
                        raise ConnectionError("server closed without HELLO_ACK rejection")
                    messages = decoder.feed(chunk)
                    if messages:
                        if len(messages) != 1:
                            raise ValueError("expected one HELLO_ACK rejection")
                        return messages[0]

    def test_python_and_go_peers_interoperate_over_mutual_tls(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            suite = load_json(
                ROOT / "test-harness/network-interoperability-cases.json"
            )
            cases_by_id = {case["id"]: case for case in suite["cases"]}
            observed = {}
            self._make_ca(directory, "ca")
            self._make_identity(
                directory, "server", "/CN=server.demo.test",
                "DNS:server.demo.test,URI:urn:osi:endpoint:example/target-01/service",
                "serverAuth",
            )
            self._make_identity(
                directory, "client", "/CN=client.demo.test",
                "URI:urn:osi:endpoint:example/client-01/service",
                "clientAuth",
            )
            server, port = self._start_server(directory)
            client = self._run_client(directory, port, directory / "ca.pem")
            self.assertEqual(client.returncode, 0, client.stderr)
            report = json.loads(client.stdout)
            self.assertEqual(report["result"], "PASS")
            self.assertEqual(report["transport"], "TCP with mutually authenticated TLS 1.3")
            self.assertEqual(report["state_report"]["interface_state"], "IDENTIFIED")
            self.assertFalse(report["state_report"]["ready"])
            observed["mutual-tls-profile-negotiation-state-query"] = (
                "Negotiated TLS 1.3 session and IDENTIFIED/NOMINAL state report."
            )
            _, server_stderr = server.communicate(timeout=15)
            self.assertEqual(server.returncode, 0, server_stderr)

            revision_server, revision_port = self._start_server(directory)
            revision_ack = self._send_hello_with_profile_revision_mismatch(
                directory, revision_port
            )
            self.assertEqual(revision_ack["type"], "HELLO_ACK")
            self.assertFalse(revision_ack["payload"]["accepted"])
            self.assertEqual(revision_ack["payload"]["selected_profiles"], [])
            self.assertEqual(revision_ack["session_id"], "NONE")
            self.assertTrue(revision_ack["payload"]["rejection_reason"])
            self.assertEqual(
                list(
                    schema_validator("osi-message.schema.json").iter_errors(
                        revision_ack
                    )
                ),
                [],
            )
            _, revision_stderr = revision_server.communicate(timeout=15)
            self.assertEqual(revision_server.returncode, 0, revision_stderr)
            observed["profile-revision-mismatch"] = (
                "Server returned rejected HELLO_ACK for a required profile revision mismatch."
            )

            self._make_ca(directory, "untrusted")
            rejected_server, rejected_port = self._start_server(directory)
            rejected_client = self._run_client(
                directory, rejected_port, directory / "untrusted.pem"
            )
            self.assertNotEqual(rejected_client.returncode, 0)
            self.assertIn("CERTIFICATE_VERIFY_FAILED", rejected_client.stderr)
            _, rejected_stderr = rejected_server.communicate(timeout=15)
            self.assertNotEqual(rejected_server.returncode, 0, rejected_stderr)
            observed["untrusted-server-certificate"] = (
                "Client rejected untrusted server certificate chain."
            )

            self._make_ca(directory, "rogue")
            rogue_certificate, rogue_client_key = self._make_identity(
                directory, "rogue-client", "/CN=rogue.demo.test",
                "URI:urn:osi:endpoint:example/client-01/service", "clientAuth",
                ca_name="rogue",
            )
            unauthenticated_server, unauthenticated_port = self._start_server(directory)
            unauthenticated_client = self._run_client(
                directory, unauthenticated_port, directory / "ca.pem",
                rogue_certificate, rogue_client_key,
            )
            self.assertNotEqual(unauthenticated_client.returncode, 0)
            _, unauthenticated_stderr = unauthenticated_server.communicate(timeout=15)
            self.assertNotEqual(unauthenticated_server.returncode, 0, unauthenticated_stderr)
            self.assertIn("unknown authority", unauthenticated_stderr)
            observed["untrusted-client-certificate"] = (
                "Server rejected untrusted client certificate chain."
            )

            wrong_identity, wrong_identity_key = self._make_identity(
                directory, "wrong-identity", "/CN=other-client.demo.test",
                "URI:urn:osi:endpoint:example/other-client/service", "clientAuth",
            )
            identity_server, identity_port = self._start_server(directory)
            identity_client = self._run_client(
                directory, identity_port, directory / "ca.pem",
                wrong_identity, wrong_identity_key,
            )
            self.assertNotEqual(identity_client.returncode, 0)
            _, identity_stderr = identity_server.communicate(timeout=15)
            self.assertNotEqual(identity_server.returncode, 0, identity_stderr)
            self.assertIn("source endpoint does not match", identity_stderr)
            observed["certificate-source-identity-mismatch"] = (
                "Server rejected source identity before state exchange."
            )

            sequence_server, sequence_port = self._start_server(directory)
            sequence_client = self._run_client(
                directory, sequence_port, directory / "ca.pem",
                state_sequence=3,
            )
            self.assertNotEqual(sequence_client.returncode, 0)
            _, sequence_stderr = sequence_server.communicate(timeout=15)
            self.assertNotEqual(sequence_server.returncode, 0, sequence_stderr)
            self.assertIn("unexpected sequence number", sequence_stderr)
            observed["out-of-order-session-sequence"] = (
                "Server rejected skipped sequence before returning a state report."
            )

            pre_session_server, pre_session_port = self._start_server(directory)
            self._send_pre_session_command(directory, pre_session_port)
            _, pre_session_stderr = pre_session_server.communicate(timeout=15)
            self.assertNotEqual(pre_session_server.returncode, 0, pre_session_stderr)
            self.assertIn("invalid type in HELLO", pre_session_stderr)
            observed["command-before-osi-session-negotiation"] = (
                "Server closed the connection before accepting the command."
            )

            self.assertEqual(set(observed), set(cases_by_id))
            cases = [
                {
                    "case_id": case_id,
                    "result": "PASS",
                    "expected": definition["expected"],
                    "observed": observed[case_id],
                    "requirement_ids": definition["requirement_ids"],
                }
                for case_id, definition in cases_by_id.items()
            ]
            go_version = subprocess.check_output(["go", "version"], text=True).split()[2]
            interop_report = {
                "osi_edition": "0.10.0",
                "report_kind": "REFERENCE_INTEROPERABILITY_SELF_TEST",
                "independent": False,
                "implementations": [
                    {
                        "role": "client",
                        "name": "OSI Python Network Reference",
                        "language": "Python",
                        "version": platform.python_version(),
                    },
                    {
                        "role": "server",
                        "name": "OSI Go Network Reference",
                        "language": "Go",
                        "version": go_version,
                    },
                ],
                "binding": "OSI-ETH-TCP-1",
                "profiles": suite["profiles"],
                "generated_at": datetime.now(timezone.utc).isoformat(
                    timespec="seconds"
                ).replace("+00:00", "Z"),
                "environment": {
                    "operating_system": platform.system(),
                    "python": platform.python_version(),
                    "go": go_version,
                },
                "results": cases,
                "summary": {
                    "total": len(cases),
                    "passed": len(cases),
                    "failed": 0,
                },
                "limitations": [
                    "self-test of repository reference peers; not an independent implementation trial",
                    "loopback-only test with temporary credentials and synthetic state",
                    "no state-changing commands, hardware, mission timing, or operational authorization",
                ],
            }
            self.assertEqual(
                list(
                    schema_validator("osi-interoperability-report.schema.json").iter_errors(
                        interop_report
                    )
                ),
                [],
            )
            report_path = os.environ.get("OSI_INTEROP_REPORT_PATH")
            if report_path:
                report_file = Path(report_path)
                report_file.parent.mkdir(parents=True, exist_ok=True)
                report_file.write_text(
                    json.dumps(interop_report, indent=2) + "\n",
                    encoding="utf-8",
                )


class CompatibilityTests(unittest.TestCase):
    def test_pre_release_revision_is_exact(self):
        self.assertTrue(compatible_revision("0.10.0", "0.10.0"))
        self.assertFalse(compatible_revision("0.8.1", "0.10.0"))

    def test_missing_dependency_is_rejected(self):
        registry = load_json(ROOT / "registry" / "profiles.json")
        record = {
            "profiles": [
                {"id": "OSI-SW-1", "revision": "0.10.0"},
            ]
        }
        errors = validate(record, registry)
        self.assertTrue(any("missing dependency" in error for error in errors))


class SimulatorTests(unittest.TestCase):
    def test_end_to_end_scenarios_reach_expected_states(self):
        self.assertEqual(run_scenario("discovery-to-safe")["final_state"], "SAFE")
        self.assertEqual(run_scenario("grapple-service-release")["final_state"], "RETREAT")
        self.assertEqual(run_scenario("power-enable-fault")["final_state"], "DEENERGIZED")

    def test_invalid_state_transition_is_rejected(self):
        registry = load_json(ROOT / "registry" / "state-machines.json")
        machine = StateMachine(registry["machines"]["grapple"])
        with self.assertRaises(ValueError):
            machine.apply("LOAD_TRANSFER_AUTHORIZED")


class FramingTests(unittest.TestCase):
    def test_decoder_handles_fragmented_and_coalesced_records(self):
        first = {"type": "HEARTBEAT", "sequence": 1}
        second = {"type": "STATE_REPORT", "sequence": 2}
        data = encode_record(first) + encode_record(second)
        decoder = FrameDecoder()
        self.assertEqual(decoder.feed(data[:2]), [])
        self.assertEqual(decoder.feed(data[2:9]), [])
        self.assertEqual(decoder.feed(data[9:]), [first, second])
        decoder.finish()

    def test_decoder_rejects_zero_and_oversized_lengths(self):
        for header in (b"\x00\x00\x00\x00", b"\x00\x00\x00\x11"):
            with self.subTest(header=header):
                decoder = FrameDecoder(max_body=16)
                with self.assertRaises(FrameError):
                    decoder.feed(header)

    def test_decoder_rejects_invalid_json_and_incomplete_streams(self):
        invalid_json = (1).to_bytes(4, "big") + b"!"
        with self.assertRaises(FrameError):
            FrameDecoder().feed(invalid_json)
        duplicate_members = b'{"a":1,"a":2}'
        frame = len(duplicate_members).to_bytes(4, "big") + duplicate_members
        with self.assertRaises(FrameError):
            FrameDecoder().feed(frame)
        decoder = FrameDecoder()
        decoder.feed(b"\x00\x00")
        with self.assertRaises(FrameError):
            decoder.finish()


if __name__ == "__main__":
    unittest.main()
