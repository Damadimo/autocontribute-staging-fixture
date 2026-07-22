"""Command-line entry point for the port parsing fixture."""

from collections.abc import Sequence
import sys

from fixture_app.ports import parse_port


def main(argv: Sequence[str] | None = None) -> int:
    """Parse one port argument, print it, and return a shell-compatible status."""
    arguments = list(sys.argv[1:] if argv is None else argv)
    if len(arguments) != 1:
        print("error: expected exactly one port argument", file=sys.stderr)
        return 2

    try:
        port = parse_port(arguments[0])
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    print(port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
