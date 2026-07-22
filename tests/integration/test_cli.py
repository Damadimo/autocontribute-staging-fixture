"""Subprocess tests for the fixture command-line interface."""

from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[2]


class PortCommandTests(unittest.TestCase):
    def run_cli(self, value: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "fixture_app", value],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )

    def test_accepts_65535(self) -> None:
        result = self.run_cli("65535")

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "65535\n")
        self.assertEqual(result.stderr, "")

    def test_rejects_65536(self) -> None:
        result = self.run_cli("65536")

        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("error: port must be between 1 and 65535", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
