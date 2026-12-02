import unittest
from evidence import changes


class ChangeTests(unittest.TestCase):
    def test_unportable_paths_are_rejected(self):
        for name in ['../case.txt', '/case.txt', 'a//b', 'C:/case.txt', 'a\\b', './note']:
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'invalid manifest'):
                changes({name: '0' * 64}, {})
        self.assertEqual(changes({'folder/case.txt': '0' * 64}, {})['missing'], ['folder/case.txt'])
