"""Enforce public function annotations using the standard library AST."""

import ast
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "fixture_app"


def check_function(
    path: Path, node: ast.FunctionDef | ast.AsyncFunctionDef
) -> list[str]:
    """Return annotation errors for one public function."""
    if node.name.startswith("_"):
        return []

    relative = path.relative_to(ROOT)
    errors: list[str] = []
    arguments = [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
    for argument in arguments:
        if argument.arg not in {"self", "cls"} and argument.annotation is None:
            errors.append(
                f"{relative}:{node.lineno}: public parameter {argument.arg} requires an annotation"
            )
    for argument in (node.args.vararg, node.args.kwarg):
        if argument is not None and argument.annotation is None:
            errors.append(
                f"{relative}:{node.lineno}: public parameter {argument.arg} requires an annotation"
            )
    if node.returns is None:
        errors.append(f"{relative}:{node.lineno}: public function {node.name} needs a return type")
    return errors


def check_file(path: Path) -> list[str]:
    """Parse one module and inspect all public functions."""
    relative = path.relative_to(ROOT)
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(relative))
    except SyntaxError as error:
        return [f"{relative}:{error.lineno}: {error.msg}"]

    errors: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            errors.extend(check_function(path, node))
    return errors


def main() -> int:
    """Check package annotation policy and return a shell-compatible status."""
    paths = sorted(PACKAGE.rglob("*.py"))
    errors = [error for path in paths for error in check_file(path)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"typecheck: checked {len(paths)} package modules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
