import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys


class ChangeTests(unittest.TestCase):
    def test_cli_rejects_a_manifest_inside_evidence(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = root / 'manifest.json'
            manifest.write_text('{}', encoding='utf-8')
            script = Path(__file__).with_name('evidence.py')
            result = subprocess.run([sys.executable, str(script), 'verify', str(root), '--manifest', str(manifest)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, '')
            self.assertIn('outside the evidence directory', result.stderr)
