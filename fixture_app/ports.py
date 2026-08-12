"""TCP port parsing."""


def parse_port(value: str) -> int:
    """Parse a base-10 TCP port in the inclusive range 1 through 65535."""
    try:
        port = int(value, 10)
    except ValueError as error:
        raise ValueError("port must be a base-10 integer") from error

    if not 1 <= port <= 65_535:
        raise ValueError("port must be between 1 and 65535")
    return port
