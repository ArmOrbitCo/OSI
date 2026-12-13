#!/usr/bin/env python3
"""Build or verify the machine-readable OSI requirement index."""

import argparse
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFINITION = re.compile(r"^- `(OSI-[A-Z]+-\d{3})`: (.+)$")
MATRIX_ROW = re.compile(
    r"^\| `(OSI-[A-Z]+-\d{3})` \| \[([^]]+)\]\(([^)]+)\) \| ([IADT, ]+) \|$"
)
METHODS = {"I", "A", "D", "T"}


def build_registry() -> dict:
    definitions = {}
    for path in sorted((ROOT / "specification").rglob("*.md")):
        if path.name == "requirements.md":
            continue
        relative = path.relative_to(ROOT / "specification").as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        line_index = 0
        while line_index < len(lines):
            line = lines[line_index]
            match = DEFINITION.match(line)
            if match:
                requirement_id, statement = match.groups()
                continuation = []
                next_index = line_index + 1
                while (
                    next_index < len(lines)
                    and lines[next_index].startswith("  ")
                    and lines[next_index].strip()
                ):
                    continuation.append(lines[next_index].strip())
                    next_index += 1
                definitions.setdefault(requirement_id, []).append(
                    {
                        "source": f"specification/{relative}",
                        "line": line_index + 1,
                        "statement": " ".join([statement, *continuation]),
                    }
                )
                line_index = next_index
            else:
                line_index += 1

    matrix = {}
    matrix_path = ROOT / "specification/requirements.md"
    for line in matrix_path.read_text(encoding="utf-8").splitlines():
        match = MATRIX_ROW.match(line)
        if match:
            requirement_id, part_title, part_path, methods_text = match.groups()
            methods = [method.strip() for method in methods_text.split(",")]
            if (
                not methods
                or not set(methods) <= METHODS
                or len(methods) != len(set(methods))
            ):
                raise ValueError(f"{requirement_id}: unknown verification method")
            matrix.setdefault(requirement_id, []).append(
                {
                    "part": part_title,
                    "part_path": f"specification/{part_path}",
                    "primary_verification_method": methods[0],
                    "supplementary_verification_methods": methods[1:],
                }
            )

    errors = []
    for requirement_id in sorted(set(definitions) | set(matrix)):
        if len(definitions.get(requirement_id, [])) != 1:
            errors.append(f"{requirement_id}: must have exactly one definition")
        if len(matrix.get(requirement_id, [])) != 1:
            errors.append(f"{requirement_id}: must have exactly one matrix row")
        if requirement_id in definitions and requirement_id in matrix:
            definition = definitions[requirement_id][0]
            row = matrix[requirement_id][0]
            if definition["source"] != row["part_path"]:
                errors.append(f"{requirement_id}: definition and matrix part differ")
            if not re.search(
                r"\b(?:MUST(?: NOT)?|SHALL(?: NOT)?|SHOULD(?: NOT)?|MAY|OPTIONAL)\b",
                definition["statement"],
            ):
                errors.append(f"{requirement_id}: statement lacks uppercase normative language")
    if errors:
        raise ValueError("\n".join(errors))

    requirements = []
    for requirement_id in sorted(definitions):
        requirement = {
            "id": requirement_id,
            **definitions[requirement_id][0],
            **matrix[requirement_id][0],
        }
        requirements.append(requirement)
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "osi_edition": (ROOT / "VERSION").read_text(encoding="utf-8").strip(),
        "source": "Generated from specification requirement clauses and verification matrix.",
        "requirements": requirements,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the checked-in index is stale")
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "specification/requirements-registry.json",
    )
    args = parser.parse_args()
    try:
        content = json.dumps(build_registry(), indent=2) + "\n"
        if args.check:
            current = args.output.read_text(encoding="utf-8")
            if current != content:
                raise ValueError(f"{args.output.relative_to(ROOT)} is stale; regenerate it")
            print(f"Verified {args.output.relative_to(ROOT)}")
        else:
            args.output.write_text(content, encoding="utf-8")
            print(f"Wrote {args.output.relative_to(ROOT)}")
    except (OSError, ValueError) as error:
        print(f"requirement registry error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
