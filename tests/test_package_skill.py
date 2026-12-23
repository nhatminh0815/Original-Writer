"""Check the portable bundle contents and overwrite protection."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def test_portable_bundle(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "skill.zip"
            command = [sys.executable, str(ROOT / "scripts" / "package_skill.py"), str(output)]
            subprocess.run(command, check=True, capture_output=True)
            with ZipFile(output) as archive:
                names = set(archive.namelist())
                self.assertIn("authentic-ai/SKILL.md", names)
                self.assertIn("authentic-ai/scripts/analyze_metrics.py", names)
                self.assertIn("authentic-ai/references/human-patterns.md", names)
                self.assertTrue(all(name.startswith("authentic-ai/") for name in names))
                self.assertEqual(len(names), 6)
                self.assertIsNone(archive.testzip())
            original = output.read_bytes()
            result = subprocess.run(command, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(output.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
