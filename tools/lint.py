"""Deterministic repository lint checks implemented with the standard library."""

import ast
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
TEXT_NAMES = {"LICENSE"}
TEXT_SUFFIXES = {".md", ".py", ".txt", ".yml", ".yaml"}
SKIPPED_PARTS = {".git", ".fixture-cache", "__pycache__"}
MAX_LINE_LENGTH = 100


def repository_files() -> list[Path]:
    """Return text files subject to deterministic style checks."""
    paths: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.is_symlink():
            continue
        relative = path.relative_to(ROOT)
        if any(part in SKIPPED_PARTS for part in relative.parts):
            continue
        if relative.parts[:2] == ("fixtures", "ignored"):
            continue
        if path.name in TEXT_NAMES or path.suffix in TEXT_SUFFIXES:
            paths.append(path)
    return sorted(paths)


def lint_file(path: Path) -> list[str]:
    """Return formatting and Python syntax errors for one file."""
    relative = path.relative_to(ROOT)
    content = path.read_text(encoding="utf-8")
    errors: list[str] = []
    if content and not content.endswith("\n"):
        errors.append(f"{relative}: missing final newline")

    for number, line in enumerate(content.splitlines(), start=1):
        if line.rstrip() != line:
            errors.append(f"{relative}:{number}: trailing whitespace")
        if "\t" in line:
            errors.append(f"{relative}:{number}: tab character")
        if len(line) > MAX_LINE_LENGTH:
            errors.append(
                f"{relative}:{number}: line is {len(line)} characters; limit is {MAX_LINE_LENGTH}"
            )

    if path.suffix == ".py":
        try:
            ast.parse(content, filename=str(relative))
        except SyntaxError as error:
            errors.append(f"{relative}:{error.lineno}: {error.msg}")
    return errors


def main() -> int:
    """Run all lint checks and return a shell-compatible status."""
    paths = repository_files()
    errors = [error for path in paths for error in lint_file(path)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"lint: checked {len(paths)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
