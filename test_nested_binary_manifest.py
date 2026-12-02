import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
from evidence import snapshot


class ChangeTests(unittest.TestCase):
    def test_binary_files_use_the_original_bytes(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'nested').mkdir()
            (root / 'nested' / 'sample.bin').write_bytes(bytes([0, 255, 13, 10]))
            (root / 'empty.txt').touch()
            report = snapshot(root)
            self.assertEqual(list(report), ['empty.txt', 'nested/sample.bin'])
            self.assertEqual(report['nested/sample.bin'], hashlib.sha256(bytes([0, 255, 13, 10])).hexdigest())
            self.assertEqual(report['empty.txt'], hashlib.sha256(b'').hexdigest())
