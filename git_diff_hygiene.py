"""Check unified diff text for whitespace defects and conflict markers."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

CONFLICT_PREFIXES = ("<<<<<<< ", "=======", ">>>>>>> ", "||||||| ")


def audit(text: str) -> list[str]:
    issues: list[str] = []
    in_hunk = False
    saw_hunk = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("@@ ") or line.startswith("@@@ "):
            in_hunk = True
            saw_hunk = True
            continue
        if line.startswith(("diff --git ", "Index: ")):
            in_hunk = False
        is_added = in_hunk and line.startswith("+") and not line.startswith("+++")
        content = line[1:] if is_added else line
        if is_added and content.rstrip(" \t") != content:
            issues.append(f"line {number}: added line has trailing whitespace")
        if content.startswith(CONFLICT_PREFIXES):
            issues.append(f"line {number}: conflict marker found")
    if not saw_hunk:
        issues.append("file: no unified diff hunk found")
    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit a patch for added-line whitespace and conflict markers")
    parser.add_argument("patch", type=Path)
    args = parser.parse_args(argv)
    try:
        text = args.patch.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    issues = audit(text)
    if issues:
        print("\n".join(issues))
        return 1
    print("Patch hygiene passed: no added-line trailing whitespace or conflict markers found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
