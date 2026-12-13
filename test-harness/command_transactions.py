#!/usr/bin/env python3
"""Deterministic command transaction ledger for conformance testing."""

import hashlib
import json

from jsonschema import Draft202012Validator


class CommandLedger:
    def __init__(self, commands: dict, machine_definition: dict):
        self.commands = {entry["operation"]: entry for entry in commands["commands"]}
        self.machine_definition = machine_definition
        self.records = {}

    @staticmethod
    def _fingerprint(request: dict) -> str:
        canonical = {
            key: request.get(key)
            for key in (
                "request_id",
                "operation",
                "expected_state",
                "expires_at_ms",
                "authorization_context",
                "parameters",
            )
        }
        payload = json.dumps(canonical, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    def _purge(self, now_ms: int) -> None:
        expired = [
            request_id
            for request_id, record in self.records.items()
            if now_ms - record["created_at_ms"] >= record["retention_ms"]
        ]
        for request_id in expired:
            del self.records[request_id]

    def submit(self, request: dict, now_ms: int, current_state: str) -> dict:
        self._purge(now_ms)
        request_id = request.get("request_id")
        operation = request.get("operation")
        if not isinstance(request_id, str) or not request_id:
            return {"status": "REJECTED", "failure_code": "INVALID_REQUEST_ID"}
        command = self.commands.get(operation)
        if command is None:
            return {"status": "REJECTED", "failure_code": "UNKNOWN_OPERATION"}

        fingerprint = self._fingerprint(request)
        previous = self.records.get(request_id)
        if previous is not None:
            if previous["fingerprint"] != fingerprint:
                return {"status": "REJECTED", "failure_code": "REQUEST_ID_CONFLICT"}
            return {"status": previous["status"], "replayed": True}

        record = {
            "fingerprint": fingerprint,
            "operation": operation,
            "status": "SUBMITTED",
            "created_at_ms": now_ms,
            "retention_ms": command["deduplication_window_ms"],
            "command": command,
        }
        self.records[request_id] = record

        expiry = request.get("expires_at_ms")
        if isinstance(expiry, bool) or not isinstance(expiry, int) or expiry <= now_ms:
            record["status"] = "EXPIRED"
            return {"status": "EXPIRED", "failure_code": "COMMAND_EXPIRED"}
        parameters = request.get("parameters", {})
        if not isinstance(parameters, dict) or {
            "request_id",
            "expected_state",
        } & parameters.keys():
            record["status"] = "REJECTED"
            return {"status": "REJECTED", "failure_code": "INVALID_COMMAND_PAYLOAD"}
        payload = {
            "request_id": request_id,
            "expected_state": request.get("expected_state"),
            **parameters,
        }
        if not Draft202012Validator(command["payload_schema"]).is_valid(payload):
            record["status"] = "REJECTED"
            return {"status": "REJECTED", "failure_code": "INVALID_COMMAND_PAYLOAD"}
        if (
            request.get("expected_state") != current_state
            or current_state not in command["allowed_source_states"]
        ):
            record["status"] = "REJECTED"
            return {"status": "REJECTED", "failure_code": "STATE_PRECONDITION_FAILED"}

        record["status"] = "ACCEPTED"
        return {"status": "ACCEPTED", "replayed": False}

    def transition(self, request_id: str, event: str) -> str:
        record = self.records.get(request_id)
        if record is None:
            raise KeyError(f"unknown request_id {request_id!r}")
        state = record["status"]
        targets = {
            (transition["from"], transition["event"]): transition["to"]
            for transition in self.machine_definition["transitions"]
        }
        target = targets.get((state, event))
        if target is None:
            raise ValueError(f"event {event!r} is not valid from {state!r}")
        record["status"] = target
        return target

    def cancel(self, request_id: str) -> str:
        record = self.records.get(request_id)
        if record is None:
            return "UNKNOWN"
        policy = record["command"]["cancellation"]
        if record["status"] == "ACCEPTED" and policy == "BEFORE_EXECUTION":
            return self.transition(request_id, "CANCEL_BEFORE_EXECUTION")
        if record["status"] == "EXECUTING" and policy == "COOPERATIVE_EXECUTION":
            return self.transition(request_id, "CANCELLATION_REQUESTED")
        return "REJECTED"

    def status(self, request_id: str, now_ms: int) -> str:
        self._purge(now_ms)
        record = self.records.get(request_id)
        return record["status"] if record is not None else "UNKNOWN"
