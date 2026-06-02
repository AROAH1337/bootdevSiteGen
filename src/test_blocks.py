import unittest

from block_funcs import BlockType, block_to_block_type


class blockTypes(unittest.TestCase):
    def test_ordered(self):
        text = """1. Cock
2. Balls
3. Beans"""
        self.assertEqual(block_to_block_type(text), BlockType.ORDERED_LIST)

    def test_unordered(self):
        text = """- Cock
- Balls
- Beans"""
        self.assertEqual(block_to_block_type(text), BlockType.UNORDERED_LIST)

    def test_quote(self):
        text = """>Cock
>Cock
>Cock"""
        self.assertEqual(block_to_block_type(text), BlockType.QUOTE)

    def test_code(self):
        text = """```\n
        Cock\nBalls
Cock```"""
        self.assertEqual(block_to_block_type(text), BlockType.CODE)

    def test_heading(self):
        text = """# One
## Two
### Three
#### Four
##### Five
###### Six"""
        self.assertEqual(block_to_block_type(text), BlockType.HEADING)

    def test_paragraph(self):
        text = """#cock
-cock
```cock```
1.cock
cock> cock"""
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)
