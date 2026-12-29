import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def run_cli(self, *args):
        # -S excludes site-packages to prove argument handling works without ML dependencies.
        return subprocess.run(
            [sys.executable, "-S", str(ROOT / "main.py"), *args],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True,
        )

    def test_help_without_ml_dependencies(self):
        result = self.run_cli("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("chest_xray_image", result.stdout)

    def test_missing_argument_without_ml_dependencies(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertIn("required", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_missing_file_or_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            for path in (directory, str(Path(directory) / "not-present.jpg")):
                with self.subTest(path=path):
                    result = self.run_cli(path)
                    self.assertEqual(result.returncode, 2)
                    self.assertIn("existing regular file", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
