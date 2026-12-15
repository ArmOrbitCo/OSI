#!/usr/bin/env python3
"""Run a deterministic in-process OSI client/server application-layer exchange."""

import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from command_transactions import CommandLedger
from tcp_framing import FrameDecoder, encode_record


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/osi-message.schema.json").read_text(encoding="utf-8"))
MESSAGE_VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def _wire_round_trip(message: dict) -> dict:
    encoded = encode_record(message)
    decoder = FrameDecoder()
    decoded = decoder.feed(encoded)
    decoder.finish()
    if len(decoded) != 1:
        raise ValueError("expected exactly one message in the framed exchange")
    received = decoded[0]
    errors = list(MESSAGE_VALIDATOR.iter_errors(received))
    if errors:
        raise ValueError(f"invalid OSI message: {errors[0].message}")
    return received


def _profile_revision_map(entries: list[dict]) -> dict[str, str]:
    revisions = {}
    for entry in entries:
        profile_id = entry["id"]
        if profile_id in revisions:
            raise ValueError(f"duplicate profile identifier {profile_id}")
        revisions[profile_id] = entry["revision"]
    return revisions


def select_compatible_profiles(
    local_profiles: list[dict],
    remote_profiles: list[dict],
    dependencies: dict[str, set[str]],
) -> list[dict]:
    local_revisions = _profile_revision_map(local_profiles)
    remote_revisions = _profile_revision_map(remote_profiles)
    selected = {
        profile_id: revision
        for profile_id, revision in remote_revisions.items()
        if local_revisions.get(profile_id) == revision
    }
    while True:
        selected_ids = set(selected)
        complete = {
            profile_id: revision
            for profile_id, revision in selected.items()
            if dependencies.get(profile_id, set()) <= selected_ids
        }
        if complete == selected:
            break
        selected = complete
    return [
        {"id": profile_id, "revision": selected[profile_id]}
        for profile_id in sorted(selected)
    ]


class ReferenceServer:
    def __init__(self, profiles: list[dict], command_ledger: CommandLedger):
        self.profiles = profiles
        registry = json.loads(
            (ROOT / "registry/profiles.json").read_text(encoding="utf-8")
        )
        self.profile_dependencies = {
            entry["id"]: set(entry["dependencies"]) for entry in registry["profiles"]
        }
        self.command_ledger = command_ledger
        self.session_id = None

    def receive(self, message: dict) -> dict:
        if message["type"] == "HELLO":
            selected = select_compatible_profiles(
                self.profiles,
                message["payload"]["profiles"],
                self.profile_dependencies,
            )
            selected_ids = {profile["id"] for profile in selected}
            accepted = "OSI-SW-1" in selected_ids
            if not accepted:
                payload = {
                    "accepted": False,
                    "selected_profiles": [],
                    "rejection_reason": "No common mandatory software profile",
                }
                session_id = "NONE"
            else:
                self.session_id = "reference-session-001"
                session_id = self.session_id
                remote_limit = message["payload"].get("maximum_record_body", 65536)
                payload = {
                    "accepted": True,
                    "selected_profiles": selected,
                    "maximum_record_body": min(65536, remote_limit),
                }
            return _wire_round_trip(
                {
                    "osi_version": "0.10.0",
                    "profile": "OSI-SW-1",
                    "message_id": "reference-hello-ack",
                    "timestamp": "2026-12-13T10:00:01Z",
                    "source": message["destination"],
                    "destination": message["source"],
                    "type": "HELLO_ACK",
                    "sequence": 1,
                    "session_id": session_id,
                    "payload": payload,
                }
            )

        if self.session_id is None or message["session_id"] != self.session_id:
            raise ValueError("message received before successful session negotiation")
        if message["type"] != "COMMAND":
            raise ValueError(f"unsupported reference message type {message['type']!r}")

        command = message["payload"]
        receipt = self.command_ledger.submit(
            {
                "request_id": command["request_id"],
                "operation": command["operation"],
                "expected_state": command["expected_state"],
                "authorization_context": command["authorization_context"],
                "expires_at_ms": 60000,
                "parameters": command["parameters"],
            },
            now_ms=1000,
            current_state="IDENTIFIED",
        )
        return _wire_round_trip(
            {
                "osi_version": "0.10.0",
                "profile": "OSI-SW-1",
                "message_id": "reference-command-ack",
                "timestamp": "2026-12-13T10:00:02Z",
                "source": message["destination"],
                "destination": message["source"],
                "type": "COMMAND_ACK",
                "sequence": 2,
                "session_id": self.session_id,
                "payload": {
                    "request_id": command["request_id"],
                    "operation": command["operation"],
                    "status": receipt["status"],
                    "receiver_time": "2026-12-13T10:00:02Z",
                    "time_quality": "SIMULATED",
                    "interface_state": "IDENTIFIED",
                    **(
                        {"failure_code": receipt["failure_code"]}
                        if "failure_code" in receipt
                        else {}
                    ),
                },
            }
        )


def run_reference_exchange() -> dict:
    commands = json.loads(
        (ROOT / "registry/commands.json").read_text(encoding="utf-8")
    )
    machines = json.loads(
        (ROOT / "registry/state-machines.json").read_text(encoding="utf-8")
    )
    ledger = CommandLedger(commands, machines["machines"]["command_transaction"])
    profile_ids = [
        "OSI-SW-1",
        "OSI-ID-1",
        "OSI-DATA-1",
        "OSI-TIME-1",
        "OSI-SEC-1",
        "OSI-VV-1",
        "OSI-SW-CMD-1",
    ]
    profile_registry = json.loads(
        (ROOT / "registry/profiles.json").read_text(encoding="utf-8")
    )
    profile_revisions = {
        profile["id"]: profile["revision"]
        for profile in profile_registry["profiles"]
    }
    profiles = [
        {"id": profile_id, "revision": profile_revisions[profile_id]}
        for profile_id in profile_ids
    ]
    client_id = "example/client-01/service"
    server_id = "example/target-01/service"
    server = ReferenceServer(profiles, ledger)
    hello = _wire_round_trip(
        {
            "osi_version": "0.10.0",
            "profile": "OSI-SW-1",
            "message_id": "reference-hello",
            "timestamp": "2026-12-13T10:00:00Z",
            "source": client_id,
            "destination": server_id,
            "type": "HELLO",
            "sequence": 1,
            "session_id": "NONE",
            "payload": {
                "authority_id": "example",
                "vehicle_id": "client-01",
                "endpoint_id": "service",
                "profiles": profiles,
            },
        }
    )
    hello_ack = server.receive(hello)
    if not hello_ack["payload"]["accepted"]:
        raise ValueError(hello_ack["payload"]["rejection_reason"])
    selected_profiles = hello_ack["payload"]["selected_profiles"]
    offered_pairs = {(profile["id"], profile["revision"]) for profile in profiles}
    selected_pairs = {
        (profile["id"], profile["revision"]) for profile in selected_profiles
    }
    if (
        not selected_pairs <= offered_pairs
        or hello_ack["session_id"] == "NONE"
    ):
        raise ValueError("server returned an invalid profile selection or session")
    if hello_ack["payload"]["maximum_record_body"] != 65536:
        raise ValueError("server returned an invalid record body limit")

    command = _wire_round_trip(
        {
            "osi_version": "0.10.0",
            "profile": "OSI-SW-1",
            "message_id": "reference-command",
            "timestamp": "2026-12-13T10:00:02Z",
            "source": client_id,
            "destination": server_id,
            "type": "COMMAND",
            "sequence": 2,
            "session_id": hello_ack["session_id"],
            "payload": {
                "request_id": "reference-request-001",
                "operation": "REQUEST_READY",
                "expected_state": "IDENTIFIED",
                "authorization_context": "example/operator",
                "expires_at": "2026-12-13T10:01:00Z",
                "parameters": {},
            },
        }
    )
    acknowledgement = server.receive(command)
    return {
        "scope": "deterministic in-process application-layer demonstration; no TLS, sockets, or hardware",
        "messages": [hello, hello_ack, command, acknowledgement],
        "command_status": acknowledgement["payload"]["status"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(run_reference_exchange(), indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
