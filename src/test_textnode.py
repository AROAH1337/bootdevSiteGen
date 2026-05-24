import unittest

from textnode import TextNode, TextType
from funcs import *

class TestTextNode(unittest.TestCase):
  def test_eq(self):
    node = TextNode("This is a text node", TextType.BOLD)
    node2 = TextNode("This is a text node", TextType.BOLD)
    self.assertEqual(node, node2)

  def test_neq(self):
    node = TextNode("This is a text node", TextType.ITALIC)
    node2 = TextNode("This is a different text node", TextType.ITALIC)
    self.assertNotEqual(node, node2)

  def test_neq_types(self):
    node = TextNode("This is a text node", TextType.CODE)
    node2 = TextNode("This is a text node", TextType.BOLD)
    self.assertNotEqual(node, node2)

  def test_text(self):
    node = TextNode("This is a text node", TextType.TEXT)
    html_node = text_node_to_html_node(node)
    self.assertEqual(html_node.tag, None)
    self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
  unittest.main()
