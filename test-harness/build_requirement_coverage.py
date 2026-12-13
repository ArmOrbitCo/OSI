#!/usr/bin/env python3
"""Build or verify requirement-to-test traceability coverage."""

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COVERAGE_NOTE = (
    "A case mapping is traceability only. It does not show that the requirement "
    "is fully verified, that all acceptance criteria are covered, or that an "
    "independent implementation passed."
)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_coverage() -> dict:
    registry = load_json(ROOT / "specification/requirements-registry.json")
    vectors = load_json(ROOT / "test-harness/conformance-vectors.json")
    network_cases = load_json(ROOT / "test-harness/network-interoperability-cases.json")

    requirements = {
        requirement["id"]: requirement
        for requirement in registry["requirements"]
    }
    vector_ids = {requirement_id: [] for requirement_id in requirements}
    for vector in vectors["vectors"]:
        for requirement_id in vector["requirement_ids"]:
            if requirement_id not in requirements:
                raise ValueError(
                    f"{vector['id']}: unknown requirement {requirement_id}"
                )
            vector_ids[requirement_id].append(vector["id"])

    network_ids = {requirement_id: [] for requirement_id in requirements}
    for case in network_cases["cases"]:
        for requirement_id in case["requirement_ids"]:
            if requirement_id not in requirements:
                raise ValueError(
                    f"{case['id']}: unknown requirement {requirement_id}"
                )
            network_ids[requirement_id].append(case["id"])

    entries = []
    for requirement_id, requirement in sorted(requirements.items()):
        vectors_for_requirement = sorted(vector_ids[requirement_id])
        network_for_requirement = sorted(network_ids[requirement_id])
        entries.append(
            {
                "id": requirement_id,
                "statement": requirement["statement"],
                "source": requirement["source"],
                "line": requirement["line"],
                "primary_verification_method": requirement[
                    "primary_verification_method"
                ],
                "supplementary_verification_methods": requirement[
                    "supplementary_verification_methods"
                ],
                "conformance_vector_ids": vectors_for_requirement,
                "network_interoperability_case_ids": network_for_requirement,
                "mapping_status": (
                    "MAPPED"
                    if vectors_for_requirement or network_for_requirement
                    else "NO_CASE_MAPPED"
                ),
            }
        )

    mapped_vectors = sum(bool(entry["conformance_vector_ids"]) for entry in entries)
    mapped_network = sum(
        bool(entry["network_interoperability_case_ids"]) for entry in entries
    )
    mapped_any = sum(entry["mapping_status"] == "MAPPED" for entry in entries)
    total = len(entries)
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "osi_edition": registry["osi_edition"],
        "coverage_note": COVERAGE_NOTE,
        "summary": {
            "total_requirements": total,
            "mapped_to_conformance_vectors": mapped_vectors,
            "mapped_to_network_cases": mapped_network,
            "mapped_to_any_registered_case": mapped_any,
            "no_registered_case_mapped": total - mapped_any,
        },
        "requirements": entries,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the checked-in coverage report is stale",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "specification/requirement-coverage.json",
    )
    args = parser.parse_args()
    try:
        content = json.dumps(build_coverage(), indent=2) + "\n"
        if args.check:
            current = args.output.read_text(encoding="utf-8")
            if current != content:
                raise ValueError(
                    f"{args.output.relative_to(ROOT)} is stale; regenerate it"
                )
            print(f"Verified {args.output.relative_to(ROOT)}")
        else:
            args.output.write_text(content, encoding="utf-8")
            print(f"Wrote {args.output.relative_to(ROOT)}")
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        print(f"requirement coverage error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
