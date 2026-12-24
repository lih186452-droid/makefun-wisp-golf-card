"""Check the contest entry and the recorded stroke counts."""

import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


class EntryTests(unittest.TestCase):
    def test_scorecard(self):
        with tempfile.TemporaryDirectory() as work:
            output = Path(work) / "preview"
            result = subprocess.run(
                [sys.executable, "-P", "-s", ROOT / "main.py"],
                cwd=work,
                env={**os.environ, "MAKEFUN_OUTPUT_DIR": str(output)},
                stdout=subprocess.PIPE,
                check=True,
            )
            self.assertEqual(result.stdout, b"")
            entry = output / "entry.png"
            self.assertTrue(entry.is_file())
            self.assertEqual(list(output.iterdir()), [entry])
            data = entry.read_bytes()
            self.assertEqual(data, (ROOT / "card.png").read_bytes())
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(struct.unpack_from(">II", data, 16), (1024, 1024))
            self.assertLess(len(data), 1024 * 1024)

    def test_strokes(self):
        for name, size in [("01-sum", 126), ("02-fizz", 243), ("03-letters", 245)]:
            with self.subTest(hole=name):
                self.assertEqual((ROOT / "holes" / f"{name}.wisp").stat().st_size, size)


if __name__ == "__main__":
    unittest.main()
