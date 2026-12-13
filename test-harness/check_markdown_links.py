#!/usr/bin/env python3
"""Check local Markdown links and report missing repository targets."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def check_links() -> list[str]:
    errors = []
    for path in sorted(ROOT.rglob("*.md")):
        if any(part in {".git", ".venv", "__pycache__"} for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8")
        for match in LINK.finditer(text):
            target = match.group(1).strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            target = target.split(maxsplit=1)[0].strip('"')
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = unquote(target.split("#", 1)[0])
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                errors.append(f"{path.relative_to(ROOT)}: link leaves repository: {target}")
                continue
            if not resolved.exists():
                errors.append(f"{path.relative_to(ROOT)}: missing local target: {target}")
    return errors


def main() -> int:
    errors = check_links()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Valid: all local Markdown links resolve")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
