from textnode import TextNode, TextType
from leafnode import LeafNode
import re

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
        return LeafNode(tag="img", value="", props={"src": text_node.url, "alt": text_node.text})
    
def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    
    if delimiter == "**":
        tag = "b"
        #text_type = TextType.BOLD
    if delimiter == "_":
        tag = "i"
        #text_type = TextType.ITALIC
    if delimiter == "`":
        tag = "code"
        #text_type = TextType.CODE
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append([node])
            continue
        texts = node.text.split(delimiter)
        if len(texts) % 3 > 0:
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
    images = re.findall(r"!{1}\[(.*?)\]\((.*?)\){1}", text)
    return images

def extract_markdown_links(text):
    links = re.findall(r"(?<!!)\[(.*?)\]\((.*?)\){1}", text)
    return links

def split_nodes_image(old_nodes):
    new_nodes = []
    
    images_pat = 'r"!{1}\[(.*?)\]\((.*?)\){1}"'
    links_pat = 'r"(?<!!)\[(.*?)\]\((.*?)\){1}"'

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append([node])
            continue
        texts = node.text.split(delimiter)
        if len(texts) % 3 > 0:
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
