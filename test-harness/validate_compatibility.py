#!/usr/bin/env python3
"""Validate declared OSI profile compatibility for one implementation record."""

import argparse
import json
import sys
from pathlib import Path


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique)


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON member {key!r}")
        result[key] = value
    return result


def compatible_revision(declared, required):
    if declared == required:
        return True
    declared_parts = tuple(map(int, declared.split(".")))
    required_parts = tuple(map(int, required.split(".")))
    if declared_parts[:2] == required_parts[:2] and declared_parts[0] == 0:
        return False
    return declared_parts[0] == required_parts[0] and declared_parts >= required_parts


def validate(record, registry):
    errors = []
    profiles = {entry["id"]: entry for entry in registry["profiles"]}
    declared_entries = record.get("profiles", [])
    declared = {}
    for entry in declared_entries:
        if isinstance(entry, str):
            declared[entry] = record.get("osi_edition", "0.10.0")
        elif isinstance(entry, dict):
            declared[entry["id"]] = entry["revision"]
    for profile_id, revision in declared.items():
        if profile_id not in profiles:
            errors.append(f"unknown profile: {profile_id}")
            continue
        if not compatible_revision(revision, profiles[profile_id]["revision"]):
            errors.append(
                f"revision mismatch: {profile_id} declares {revision}, registry requires {profiles[profile_id]['revision']}"
            )
        for dependency in profiles[profile_id]["dependencies"]:
            if dependency not in declared:
                errors.append(f"{profile_id} missing dependency {dependency}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--registry", type=Path, default=Path("registry/profiles.json"))
    args = parser.parse_args()
    try:
        record = load_json(args.record)
        registry = load_json(args.registry)
        errors = validate(record, registry)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"validation error: {error}", file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Compatible: {args.record}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
