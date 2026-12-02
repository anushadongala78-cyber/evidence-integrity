import unittest
from pathlib import Path
from unittest.mock import Mock
from evidence import snapshot


class ChangeTests(unittest.TestCase):
    def test_reports_unsupported_entry(self):
        root, entry = Mock(), Mock()
        root.is_dir.return_value = True
        root.is_symlink.return_value = False
        root.is_junction.return_value = False
        root.rglob.return_value = [entry]
        entry.is_symlink.return_value = False
        entry.is_junction.return_value = False
        entry.is_file.return_value = False
        entry.is_dir.return_value = False
        entry.relative_to.return_value = Path('special-entry')
        with self.assertRaisesRegex(ValueError, 'unsupported evidence entry: special-entry'):
            snapshot(root)
