import unittest

import funcs
from textnode import TextNode, TextType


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

    def test_split_nodes_images(self):
        nodes = [
            TextNode(
                "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
                TextType.TEXT,
            ),
            TextNode(
                "This is another text node with nothing embedded in it at all!",
                TextType.TEXT,
            ),
            TextNode(
                "This is one more node with an ![image](https://i.imgur.com/zjjcJKZ.png)",
                TextType.TEXT,
            ),
            TextNode(
                "And this is one that's not a texttype text node",
                TextType.BOLD,
            ),
        ]
        new_nodes = funcs.split_nodes_image(nodes)
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
                TextNode(
                    "This is another text node with nothing embedded in it at all!",
                    TextType.TEXT,
                ),
                TextNode("This is one more node with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(
                    "And this is one that's not a texttype text node", TextType.BOLD
                ),
            ],
            new_nodes,
        )

    def test_split_nodes_links(self):
        nodes = [
            TextNode(
                "This is text with a [link](https://i.imgur.com/zjjcJKZ.png) and another [second link](https://i.imgur.com/3elNhQu.png)",
                TextType.TEXT,
            ),
            TextNode(
                "This is another text node with nothing embedded in it at all!",
                TextType.TEXT,
            ),
            TextNode(
                "This is one more node with a [link](https://i.imgur.com/zjjcJKZ.png)",
                TextType.TEXT,
            ),
            TextNode(
                "And this is one that's not a texttype text node",
                TextType.BOLD,
            ),
        ]
        new_nodes = funcs.split_nodes_link(nodes)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second link", TextType.LINK, "https://i.imgur.com/3elNhQu.png"
                ),
                TextNode(
                    "This is another text node with nothing embedded in it at all!",
                    TextType.TEXT,
                ),
                TextNode("This is one more node with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(
                    "And this is one that's not a texttype text node", TextType.BOLD
                ),
            ],
            new_nodes,
        )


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
        self.assertListEqual(
            [
                ("image", "https://i.imgur.com/zjjcJKZ.png"),
                ("images", "https://aroah.website/images/welcome.gif"),
            ],
            matches,
        )

    def test_extract_markdown_images_invalid(self):
        matches = funcs.extract_markdown_images(
            "This is text with an incorrectly embedded [image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertEqual(None, matches)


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
        self.assertListEqual(
            [("link", "https://aroah.website"), ("cock", "https://your.cock")], matches
        )

    def test_extract_markdown_links_invalid(self):
        matches = funcs.extract_markdown_links(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertEqual(None, matches)


class processText(unittest.TestCase):
    def test_text_to_textnodes(self):
        list = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode(
                "obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"
            ),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        processed = funcs.text_to_textnodes(
            "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        )
        # print(f"Processed text: {processed}")
        self.assertListEqual(
            list,
            processed,
        )


class blockDown(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = funcs.markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )


class blockHTML(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = funcs.markdown_to_html_node(md)
        # print(node)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = funcs.markdown_to_html_node(md)
        html = node.to_html()
        # print(f"Resultant HTML: {html}")
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
