#!/usr/bin/env python3
"""Validate ICD structure, profile dependencies, and profile-specific sections."""

import argparse
import json
import math
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

from validate_compatibility import validate as validate_profiles


ROOT = Path(__file__).resolve().parents[1]


def load_json(path: Path):
    def unique_members(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON member {key!r}")
            result[key] = value
        return result

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_members)


def validate(record: dict, schema: dict, registry: dict) -> list[str]:
    Draft202012Validator.check_schema(schema)
    schema_validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = [
        f"{'/'.join(map(str, error.absolute_path)) or '<root>'}: {error.message}"
        for error in schema_validator.iter_errors(record)
    ]
    if not isinstance(record, dict) or not isinstance(registry, dict):
        return errors
    profile_entries = record.get("profiles", [])
    valid_profiles = isinstance(profile_entries, list) and all(
        isinstance(entry, str) for entry in profile_entries
    )
    if valid_profiles:
        errors.extend(validate_profiles(record, registry))
    if record.get("osi_edition") != registry.get("osi_edition"):
        errors.append(
            "osi_edition does not match the profile registry edition "
            f"{registry.get('osi_edition')}"
        )
    declared = set(profile_entries) if valid_profiles else set()
    seen_limit_ids = set()
    limit_records = record.get("quantitative_limits", [])
    if not isinstance(limit_records, list):
        return errors
    for index, limit in enumerate(limit_records):
        if not isinstance(limit, dict):
            continue
        path = f"quantitative_limits[{index}]"
        limit_id = limit.get("limit_id")
        if isinstance(limit_id, str) and limit_id in seen_limit_ids:
            errors.append(f"{path}: duplicate limit_id {limit_id!r}")
        if isinstance(limit_id, str):
            seen_limit_ids.add(limit_id)
        applicable_profiles = limit.get("applies_to_profiles", [])
        if isinstance(applicable_profiles, list) and all(
            isinstance(profile, str) for profile in applicable_profiles
        ):
            if not set(applicable_profiles) <= declared:
                errors.append(f"{path}: applies_to_profiles contains an undeclared profile")
        values = {
            key: limit[key]
            for key in ("minimum", "nominal", "maximum")
            if key in limit
        }
        numeric_values = all(
            isinstance(value, (int, float)) and not isinstance(value, bool)
            for value in values.values()
        )
        if numeric_values and any(
            not math.isfinite(value) for value in values.values()
        ):
            errors.append(f"{path}: limit values must be finite numbers")
        if numeric_values and "minimum" in values and "maximum" in values:
            if values["minimum"] > values["maximum"]:
                errors.append(f"{path}: minimum exceeds maximum")
        if numeric_values and "nominal" in values:
            if "minimum" in values and values["nominal"] < values["minimum"]:
                errors.append(f"{path}: nominal is below minimum")
            if "maximum" in values and values["nominal"] > values["maximum"]:
                errors.append(f"{path}: nominal exceeds maximum")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument(
        "--schema", type=Path, default=ROOT / "schemas/osi-interface-control-record.schema.json"
    )
    parser.add_argument(
        "--registry", type=Path, default=ROOT / "registry/profiles.json"
    )
    args = parser.parse_args()
    try:
        record = load_json(args.record)
        schema = load_json(args.schema)
        registry = load_json(args.registry)
        errors = validate(record, schema, registry)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"validation error: {error}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Valid ICD: {args.record}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
