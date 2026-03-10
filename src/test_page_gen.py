import unittest
from page_gen import extract_title

class TestPageGen(unittest.TestCase):
    def test_extract_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")