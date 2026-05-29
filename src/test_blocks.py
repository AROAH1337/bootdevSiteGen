import unittest

from blocks import BlockType, block_to_block_type


class blockTypes(unittest.TestCase):
    def test_ordered(self):
        text = """1. Cock
2. Balls
3. Beans"""
        self.assertEqual(block_to_block_type(text), BlockType.ORDERED_LIST)
