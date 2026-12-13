#!/usr/bin/env python3
"""Build or verify requirement-linked, unexecuted verification procedure outlines."""

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

PROCEDURE_STEPS = {
    "I": [
        "Identify the controlled artifacts and implementation configuration relevant to the requirement.",
        "Inspect those artifacts against the complete requirement statement and record evidence locations.",
        "Record findings, discrepancies, and their disposition; do not infer compliance from missing evidence.",
    ],
    "A": [
        "Identify the approved analytical method, model, input sources, assumptions, and implementation configuration.",
        "Evaluate the requirement using the identified method and retain calculations, uncertainty, and margins.",
        "Compare the conclusion with the requirement and record the independent review and any unresolved discrepancy.",
    ],
    "D": [
        "Record the controlled configuration, approved preconditions, safety controls, and observation method.",
        "Demonstrate the required behavior in the representative environment and capture the observable results.",
        "Compare observations with approved, requirement-specific acceptance criteria and retain anomalies and evidence.",
    ],
    "T": [
        "Record the controlled configuration, initial conditions, stimuli, instrumentation, and approved test limits.",
        "Execute the requirement-specific test cases, including applicable nominal, boundary, invalid-input, and fault cases.",
        "Compare measured results with approved, requirement-specific pass/fail criteria and retain anomalies and evidence.",
    ],
}


def build_catalog() -> dict:
    registry = json.loads(
        (ROOT / "specification/requirements-registry.json").read_text(
            encoding="utf-8"
        )
    )
    procedures = []
    for requirement in registry["requirements"]:
        method = requirement["primary_verification_method"]
        procedures.append(
            {
                "procedure_id": f"OSI-VP-{requirement['id']}",
                "requirement_id": requirement["id"],
                "source": requirement["source"],
                "source_line": requirement["line"],
                "method": method,
                "status": "PLANNED",
                "execution_readiness": "NOT_READY",
                "statement": requirement["statement"],
                "steps": PROCEDURE_STEPS[method],
                "acceptance_criteria": (
                    "Before execution, define approved, requirement-specific "
                    "pass/fail criteria that demonstrate the complete normative "
                    "statement and explicitly disposition deviations."
                ),
                "required_evidence": [
                    "controlled implementation configuration and procedure revision",
                    "method-specific inputs, conditions, instruments, or inspected artifacts",
                    "observations or analysis results and requirement-specific acceptance decision",
                    "anomalies, deviations, reviewer, and retained evidence references",
                ],
            }
        )

    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "catalog_id": "OSI-VERIFICATION-PROCEDURE-OUTLINES",
        "osi_edition": registry["osi_edition"],
        "status": "PLANNING_ASSETS_ONLY_NOT_EXECUTED",
        "notice": (
            "These generated outlines are planning assets, not executable test "
            "procedures, verification results, objective evidence, or proof of "
            "conformance. Complete and approve requirement-specific setup and "
            "acceptance criteria before execution."
        ),
        "source": "Generated from the requirement registry; one outline per requirement.",
        "procedures": procedures,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the checked-in catalog is stale",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "specification/verification/procedure-catalog.json",
    )
    args = parser.parse_args()
    try:
        content = json.dumps(build_catalog(), indent=2) + "\n"
        if args.check:
            current = args.output.read_text(encoding="utf-8")
            if current != content:
                raise ValueError(f"{args.output.relative_to(ROOT)} is stale; regenerate it")
            print(f"Verified {args.output.relative_to(ROOT)}")
        else:
            args.output.write_text(content, encoding="utf-8")
            print(f"Wrote {args.output.relative_to(ROOT)}")
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        print(f"verification procedure catalog error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
