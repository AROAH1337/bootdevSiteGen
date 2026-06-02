import re

from block_funcs import BlockType, block_to_block_type
from leafnode import LeafNode
from src.parentnode import ParentNode
from textnode import TextNode, TextType


def text_node_to_html_node(text_node):
    if text_node.text_type == TextType.TEXT:
        return LeafNode(tag=None, value=text_node.text)

    if text_node.text_type == TextType.BOLD:
        return LeafNode(tag="b", value=text_node.text)

    if text_node.text_type == TextType.ITALIC:
        return LeafNode(tag="i", value=text_node.text)

    if text_node.text_type == TextType.CODE:
        return LeafNode(tag="code", value=text_node.text)

    if text_node.text_type == TextType.LINK:
        return LeafNode(tag="a", props={"href": text_node.url}, value=text_node.text)

    if text_node.text_type == TextType.IMAGE:
        return LeafNode(
            tag="img", value="", props={"src": text_node.url, "alt": text_node.text}
        )


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    """
    if delimiter == "**":
        tag = "b"
        text_type = TextType.BOLD
    if delimiter == "_":
        tag = "i"
        text_type = TextType.ITALIC
    if delimiter == "`":
        tag = "code"
        text_type = TextType.CODE
    """
    for node in old_nodes:
        # print(f"Current node: {node}")
        if node.text_type != TextType.TEXT:
            new_nodes.extend([node])
            continue
        texts = node.text.split(delimiter)
        # print(f"Looking for {delimiter}s. Current text: {texts}")
        if len(texts) % 3 > 0 and len(texts) > 1:
            raise ValueError(f"Missing matching {delimiter}!")
        s = 0
        for text in texts:
            s += 1
            if s == 1:
                new_nodes.append(TextNode(text=text, text_type=TextType.TEXT))
            if s == 2:
                new_nodes.append(TextNode(text=text, text_type=text_type))
            if s == 3:
                new_nodes.append(TextNode(text=text, text_type=TextType.TEXT))
    return new_nodes


def extract_markdown_images(text):
    images = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    if images == []:
        return None
    return images


def extract_markdown_links(text):
    links = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)
    if links == []:
        return None
    return links


def process_node(node, itemtype):
    new_nodes = []
    if node.text_type != TextType.TEXT:
        return [node]
    try:
        if itemtype == "image":
            item = extract_markdown_images(node.text)[0]
        else:
            item = extract_markdown_links(node.text)[0]
    except TypeError:
        item = None
    if item is None:
        return [node]
    if itemtype == "image":
        new_item_node = TextNode(text=item[0], text_type=TextType.IMAGE, url=item[1])
        texts = node.text.split(f"![{item[0]}]({item[1]})", 1)
    else:
        new_item_node = TextNode(text=item[0], text_type=TextType.LINK, url=item[1])
        texts = node.text.split(f"[{item[0]}]({item[1]})", 1)
    new_text_node = TextNode(texts[0], TextType.TEXT)
    if len(new_text_node.text) > 0:
        new_nodes.append(new_text_node)
    new_nodes.append(new_item_node)
    new_text = texts[1]
    if len(new_text) > 0:
        remaining_text = TextNode(new_text, TextType.TEXT)
        new_nodes.extend(process_node(remaining_text, itemtype))
    else:
        return new_nodes
    return new_nodes


def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        new_node = process_node(node, "image")
        new_nodes.extend(new_node)
    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        new_node = process_node(node, "link")
        new_nodes.extend(new_node)
    return new_nodes


def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes


def markdown_to_blocks(markdown):
    blocks = []
    split_strings = markdown.split("\n\n")
    for line in split_strings:
        line = line.strip()
        if line == "":
            continue
        else:
            blocks.append(line)
    return blocks


def blocks_to_nodes(blocks):
    outnodes = []
    for block in blocks:
        tag = ""
        children = []
        type = block_to_block_type(block)
        if type == BlockType.PARAGRAPH:
            block = block.replace("\n", " ")
            tag = "p"
            children = text_to_children(block)
        if type == BlockType.HEADING:
            h = re.findall(r"^#{1,6}", block)[0]
            hsize = len(h)
            block = block.replace(f"{h} ", "")
            tag = f"h{hsize}"
            children = text_to_children(block)
        if type == BlockType.CODE:
            block = block.replace("```\n", "").replace("```", "")
            # block = block.replace("\n", "\\n")
            outnodes.append(
                ParentNode(
                    tag="pre",
                    children=[text_node_to_html_node(TextNode(block, TextType.CODE))],
                )
            )
            continue
        if type == BlockType.QUOTE:
            if block[:2] == "> ":
                block = block[2:]
            elif block[0] == ">":
                block = block[1:]
            block = block.replace("\n> ", "\n")
            block = block.replace("\n>", "\n")
            tag = "blockquote"
            children = text_to_children(block)
        if type == BlockType.ORDERED_LIST:
            tag = "ol"
            children = text_to_children(block)
        if type == BlockType.UNORDERED_LIST:
            tag = "ul"
            children = text_to_children(block)
        if children == []:
            raise ValueError(f"No text in block {block}!")
        if tag == "":
            raise ValueError(f"No tag identified for {block}!")
        outnodes.append(ParentNode(tag=tag, children=children))
    # print(f"created ParentNodes {outnodes}")
    return outnodes


def text_to_children(text):
    children = []
    # print(f"turning {text} into text nodes")
    textchildren = text_to_textnodes(text)
    for node in textchildren:
        # print(f"{node} being turned into LeafNode")
        children.append(text_node_to_html_node(node))
        # print(f"created {text_node_to_html_node(node)}")
    return children


def markdown_to_html_node(markdown):
    # print("processing into blocks")
    blocks = markdown_to_blocks(markdown)
    # print("processing blocks into nodes")
    blocknodes = blocks_to_nodes(blocks)
    # print("returning parent div")
    # print(blocknodes)
    return ParentNode(tag="div", children=blocknodes)
