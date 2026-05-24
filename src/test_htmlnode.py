from htmlnode import HTMLNode
import unittest

class TestHTMLNode(unittest.TestCase):
  def test_to_html(self):
    node = HTMLNode()
    try:
      node.to_html()
      return False
    except:
      return True

  def test_props_to_html_blank(self):
    node = HTMLNode()
    return node.props_to_html()

  def test_props_to_html_a(self):
    node = HTMLNode("a", "Click here", [], {"href": "https://aroah.website", "target": "_blank"})
    return node.props_to_html()

  def test_repr(self):
    child_node = HTMLNode("b", "READ ")
    main_node = HTMLNode("h1", "This", [child_node])
    return main_node

if __name__ == "__main__":
  unittest.main()
