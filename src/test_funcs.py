from textnode import TextNode, TextType
from leafnode import LeafNode
import funcs
import unittest

class splitNodes(unittest.TestCase):
    def test_split_nodes_delimiter_bold(self):
        node1 = TextNode("You're one **bold** motherfucker.", TextType.TEXT)
        node2 = TextNode("How about some _italic_ pizza?", TextType.TEXT)
        node3 = TextNode("I can see the `code`.", TextType.TEXT)
        nodes = []
        nodes.append(funcs.split_nodes_delimiter([node1], "**", TextType.BOLD))
        nodes.append(funcs.split_nodes_delimiter([node2], "_", TextType.ITALIC))
        nodes.append(funcs.split_nodes_delimiter([node3], "`", TextType.CODE))
        self.assertEqual(len(nodes), 3)

class imageEmbed(unittest.TestCase):    
    def test_extract_markdown_images(self):
        matches = funcs.extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_images_multiple(self):
        matches = funcs.extract_markdown_images(
            "This is text with not just one ![image](https://i.imgur.com/zjjcJKZ.png) but two ![images](https://aroah.website/images/welcome.gif)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png"), ("images", "https://aroah.website/images/welcome.gif")], matches)

    def test_extract_markdown_images_invalid(self):
        matches = funcs.extract_markdown_images(
            "This is text with an incorrectly embedded [image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([], matches)

class linkEmbed(unittest.TestCase):        
    def test_extract_markdown_links(self):
        matches = funcs.extract_markdown_links(
            "This is text with a [link](https://aroah.website)"
        )
        self.assertListEqual([("link", "https://aroah.website")], matches)

    def test_extract_markdown_links_multiple(self):
        matches = funcs.extract_markdown_links(
            "This is text with my [link](https://aroah.website) and your [cock](https://your.cock)."
        )
        self.assertListEqual([("link", "https://aroah.website"), ("cock", "https://your.cock")], matches)

    def test_extract_markdown_links_invalid(self):
        matches = funcs.extract_markdown_links(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([], matches)
        
