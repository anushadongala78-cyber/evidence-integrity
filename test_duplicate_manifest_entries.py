import unittest
import json
from evidence import unique_manifest_entries


class ChangeTests(unittest.TestCase):
    def test_manifest_entry_cannot_be_overwritten(self):
        with self.assertRaisesRegex(ValueError, 'duplicate manifest entry'):
            json.loads('{"note.txt":"first","note.txt":"second"}', object_pairs_hook=unique_manifest_entries)
