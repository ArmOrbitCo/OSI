#!/usr/bin/env python3
"""Run the Python side of the OSI Go/Python network interoperability demo."""

import argparse
import json
import socket
import ssl
import sys
from datetime import datetime, timezone
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from tcp_framing import FrameDecoder, encode_record


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads(
    (ROOT / "schemas/osi-message.schema.json").read_text(encoding="utf-8")
)
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
PROFILE_REGISTRY = json.loads(
    (ROOT / "registry/profiles.json").read_text(encoding="utf-8")
)
PROFILE_DEPENDENCIES = {
    profile["id"]: set(profile["dependencies"])
    for profile in PROFILE_REGISTRY["profiles"]
}
PROFILE_REVISIONS = {
    profile["id"]: profile["revision"] for profile in PROFILE_REGISTRY["profiles"]
}
PROFILE_IDS = [
    "OSI-SW-1",
    "OSI-ID-1",
    "OSI-DATA-1",
    "OSI-TIME-1",
    "OSI-SEC-1",
]
PROFILES = [
    {"id": profile_id, "revision": PROFILE_REVISIONS[profile_id]}
    for profile_id in PROFILE_IDS
]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def validate_message(message: dict, expected_type: str) -> None:
    errors = list(VALIDATOR.iter_errors(message))
    if errors:
        raise ValueError(f"invalid {expected_type}: {errors[0].message}")
    if message["type"] != expected_type:
        raise ValueError(f"expected {expected_type}, received {message['type']}")


def receive_record(connection: ssl.SSLSocket, decoder: FrameDecoder) -> dict:
    while True:
        chunk = connection.recv(4096)
        if not chunk:
            decoder.finish()
            raise ConnectionError("peer closed before returning a complete record")
        messages = decoder.feed(chunk)
        if messages:
            if len(messages) != 1:
                raise ValueError("expected exactly one response record")
            return messages[0]


def run(args: argparse.Namespace) -> dict:
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.minimum_version = ssl.TLSVersion.TLSv1_3
    context.maximum_version = ssl.TLSVersion.TLSv1_3
    context.load_verify_locations(cafile=str(args.ca))
    context.load_cert_chain(certfile=str(args.client_cert), keyfile=str(args.client_key))
    context.check_hostname = True
    decoder = FrameDecoder()
    source = "example/client-01/service"
    destination = "example/target-01/service"

    with socket.create_connection((args.host, args.port), timeout=args.timeout) as raw:
        raw.settimeout(args.timeout)
        with context.wrap_socket(raw, server_hostname=args.server_name) as connection:
            cert = connection.getpeercert()
            uri_sans = {
                value for kind, value in cert.get("subjectAltName", ()) if kind == "URI"
            }
            if args.expected_server_uri not in uri_sans:
                raise ssl.SSLCertVerificationError(
                    "authenticated server certificate lacks the expected OSI endpoint URI"
                )

            hello = {
                "osi_version": "0.10.0",
                "profile": "OSI-SW-1",
                "message_id": "interop-python-hello",
                "timestamp": utc_now(),
                "source": source,
                "destination": destination,
                "type": "HELLO",
                "sequence": 1,
                "session_id": "NONE",
                "payload": {
                    "authority_id": "example",
                    "vehicle_id": "client-01",
                    "endpoint_id": "service",
                    "profiles": PROFILES,
                    "implementation_id": "osi-python-network-reference-0.10.0",
                    "maximum_record_body": 65536,
                },
            }
            validate_message(hello, "HELLO")
            connection.sendall(encode_record(hello))
            hello_ack = receive_record(connection, decoder)
            validate_message(hello_ack, "HELLO_ACK")
            if not hello_ack["payload"]["accepted"]:
                raise ValueError(hello_ack["payload"]["rejection_reason"])
            if (
                hello_ack["source"] != destination
                or hello_ack["destination"] != source
                or hello_ack["session_id"] == "NONE"
            ):
                raise ValueError("HELLO_ACK does not match the negotiated endpoints")
            selected_profiles = hello_ack["payload"]["selected_profiles"]
            selected = {
                profile["id"]: profile["revision"] for profile in selected_profiles
            }
            offered = {profile["id"]: profile["revision"] for profile in PROFILES}
            if (
                len(selected) != len(selected_profiles)
                or "OSI-SW-1" not in selected
                or any(
                    offered.get(profile_id) != revision
                    for profile_id, revision in selected.items()
                )
            ):
                raise ValueError("server selected an unsupported or incomplete profile set")
            for profile in selected:
                if not PROFILE_DEPENDENCIES.get(profile, set()) <= set(selected):
                    raise ValueError(
                        f"server selected {profile} without its registered dependencies"
                    )
            negotiated_limit = hello_ack["payload"].get("maximum_record_body")
            if not isinstance(negotiated_limit, int) or not 1 <= negotiated_limit <= 65536:
                raise ValueError("server negotiated an invalid record-body limit")
            decoder = FrameDecoder(max_body=negotiated_limit)

            state_request = {
                "osi_version": "0.10.0",
                "profile": "OSI-SW-1",
                "message_id": "interop-python-state-request",
                "timestamp": utc_now(),
                "source": source,
                "destination": destination,
                "type": "STATE_REQUEST",
                "sequence": args.state_sequence,
                "session_id": hello_ack["session_id"],
                "payload": {"requested_fields": ["interface_state", "health", "ready"]},
            }
            validate_message(state_request, "STATE_REQUEST")
            connection.sendall(
                encode_record(state_request, max_body=negotiated_limit)
            )
            state_report = receive_record(connection, decoder)
            validate_message(state_report, "STATE_REPORT")
            if (
                state_report["session_id"] != hello_ack["session_id"]
                or state_report["source"] != destination
                or state_report["destination"] != source
                or state_report["sequence"] != 2
            ):
                raise ValueError("state report does not match the negotiated session or endpoints")
            return {
                "result": "PASS",
                "client": "Python 3 reference client",
                "server": "Go standard-library reference server",
                "transport": "TCP with mutually authenticated TLS 1.3",
                "selected_profiles": sorted(selected),
                "maximum_record_body": negotiated_limit,
                "session_id": hello_ack["session_id"],
                "state_report": state_report["payload"],
                "limitations": [
                    "loopback/reference interoperability demonstration only",
                    "read-only state query; no command or physical actuation",
                    "test certificates and synthetic state are not operational credentials or evidence",
                ],
            }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--ca", type=Path, required=True)
    parser.add_argument("--client-cert", type=Path, required=True)
    parser.add_argument("--client-key", type=Path, required=True)
    parser.add_argument("--server-name", default="server.demo.test")
    parser.add_argument(
        "--expected-server-uri",
        default="urn:osi:endpoint:example/target-01/service",
    )
    parser.add_argument("--timeout", type=float, default=5.0)
    parser.add_argument("--state-sequence", type=int, default=2)
    args = parser.parse_args()
    try:
        print(json.dumps(run(args), indent=2))
    except (OSError, ValueError, ssl.SSLError, ConnectionError) as error:
        print(f"network demo error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
