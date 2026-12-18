import unittest
from text_features import encode
class TextTests(unittest.TestCase):
    def test_unicode_counts_and_empty(self):
        self.assertEqual(encode("سلام سلام WORLD")["features"], encode("سلام سلام world")["features"])
        self.assertEqual(sum(encode("سلام سلام WORLD")["features"]), 3)
        self.assertEqual(sum(encode("")["features"]), 0)
