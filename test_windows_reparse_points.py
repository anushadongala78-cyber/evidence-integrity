import unittest
from types import SimpleNamespace
from unittest.mock import Mock
from evidence import is_link
import stat


class ChangeTests(unittest.TestCase):
    def test_detects_reparse_attribute(self):
        path = Mock()
        path.is_symlink.return_value = False
        path.lstat.return_value = SimpleNamespace(st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT)
        self.assertTrue(is_link(path))
        path.lstat.return_value.st_file_attributes = 0
        self.assertFalse(is_link(path))
