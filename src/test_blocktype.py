import unittest
from blocktype import BlockType, block_to_block_type

class BlockTypeTest(unittest.TestCase):
    def test_heading1(self):
        var = block_to_block_type("# Heading 1")
        self.assertEqual(BlockType.HEADING, var)