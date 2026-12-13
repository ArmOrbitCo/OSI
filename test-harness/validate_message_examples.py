#!/usr/bin/env python3
"""Validate one illustrative message for every registered OSI message type."""

import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from validate_icd import load_json


ROOT = Path(__file__).resolve().parents[1]


def validate(examples: dict, registry: dict, schema: dict) -> list[str]:
    Draft202012Validator.check_schema(schema)
    errors = []
    expected = {entry["type"] for entry in registry["messages"]}
    messages = examples.get("messages", [])
    actual = [message.get("type") for message in messages]
    if len(actual) != len(set(actual)):
        errors.append("message examples contain duplicate message types")
    if set(actual) != expected:
        errors.append(
            f"message example types differ from registry: "
            f"missing={sorted(expected - set(actual))}, "
            f"unregistered={sorted(set(actual) - expected)}"
        )
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for index, message in enumerate(messages):
        for error in validator.iter_errors(message):
            errors.append(f"messages[{index}] {error.json_path}: {error.message}")
    return errors


def main() -> int:
    try:
        errors = validate(
            load_json(ROOT / "examples/osi-message-examples.json"),
            load_json(ROOT / "registry/message-types.json"),
            load_json(ROOT / "schemas/osi-message.schema.json"),
        )
    except (OSError, ValueError) as error:
        print(f"validation error: {error}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Valid: all registered message types have schema-valid examples")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
