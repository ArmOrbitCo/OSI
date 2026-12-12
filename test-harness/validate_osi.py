#!/usr/bin/env python3
"""Validate one JSON record against an OSI JSON Schema."""

import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError, ValidationError


def _unique_object(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON member {key!r}")
        result[key] = value
    return result


def load_json(path: Path):
    return json.loads(
        path.read_text(encoding="utf-8"),
        object_pairs_hook=_unique_object,
    )


def validate(schema_path: Path, record_path: Path) -> list[str]:
    schema = load_json(schema_path)
    record = load_json(record_path)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
    return [
        f"{record_path}:{'/'.join(map(str, error.path)) or '<root>'}: {error.message}"
        for error in errors
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", required=True, type=Path, help="JSON Schema path")
    parser.add_argument("record", type=Path, help="JSON record path")
    args = parser.parse_args()

    try:
        errors = validate(args.schema, args.record)
    except (OSError, json.JSONDecodeError, SchemaError, ValidationError, ValueError) as error:
        print(f"validation error: {error}", file=sys.stderr)
        return 2

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Valid: {args.record}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
