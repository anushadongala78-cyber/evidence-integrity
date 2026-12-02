from pathlib import Path
import tempfile
import unittest
from evidence import changes, snapshot


class EvidenceTests(unittest.TestCase):
    def test_reports_all_three_types_of_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'a.txt').write_bytes(b'original')
            (root / 'b.txt').touch()
            start = snapshot(root)
            (root / 'a.txt').write_bytes(b'edited')
            (root / 'b.txt').unlink()
            (root / 'c.txt').touch()
            self.assertEqual(changes(start, snapshot(root)), {'added': ['c.txt'], 'changed': ['a.txt'], 'missing': ['b.txt']})

    def test_rejects_malformed_hash(self):
        with self.assertRaisesRegex(ValueError, 'invalid manifest'):
            changes({'a': '123'}, {})
