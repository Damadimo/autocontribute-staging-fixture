"""Unit tests for TCP port parsing."""

import unittest

from fixture_app.ports import parse_port


class PortParsingTests(unittest.TestCase):
    def test_accepts_lower_boundary(self) -> None:
        self.assertEqual(parse_port("1"), 1)

    def test_accepts_upper_boundary(self) -> None:
        self.assertEqual(parse_port("65535"), 65_535)

    def test_rejects_zero(self) -> None:
        with self.assertRaisesRegex(ValueError, "between 1 and 65535"):
            parse_port("0")

    def test_rejects_noninteger(self) -> None:
        with self.assertRaisesRegex(ValueError, "base-10 integer"):
            parse_port("not-a-port")

    def test_rejects_65536(self) -> None:
        with self.assertRaisesRegex(ValueError, "between 1 and 65535"):
            parse_port("65536")


if __name__ == "__main__":
    unittest.main()
