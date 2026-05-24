from textnode import TextNode, TextType

def main():
  type = TextType(TextType.LINK)
  node = TextNode(text="This is some anchor text", text_type=type, url="https://www.boot.dev")
  print(node)

main()
