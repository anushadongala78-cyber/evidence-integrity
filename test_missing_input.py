from pathlib import Path
import subprocess
import sys
import unittest


class MissingInputTests(unittest.TestCase):
    def test_missing_input_is_reported(self):
        result = subprocess.run(
            [sys.executable, 'evidence.py', 'snapshot', 'missing-folder'],
            cwd=Path(__file__).resolve().parent, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')
        self.assertTrue(result.stderr.strip())
