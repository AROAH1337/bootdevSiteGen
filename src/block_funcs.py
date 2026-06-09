import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"
    LIST_ITEMS = "list_items"


def block_to_block_type(text):
    # print(f"Any headings in {text}?")
    if re.findall(r"^#{1,6} .*", text, re.MULTILINE) != []:
        # print("That's a heading!")
        return BlockType.HEADING
    if re.findall(r"^`{3}\s[\s\S]*?`{3}", text) != []:
        return BlockType.CODE
    if len(re.findall(r"^\>", text, re.MULTILINE)) == len(text.splitlines()):
        return BlockType.QUOTE
    if len(re.findall(r"^- ", text, re.MULTILINE)) == len(text.splitlines()):
        return BlockType.UNORDERED_LIST
    ordered = True
    linecount = 1
    for line in text.splitlines():
        if not line.startswith(f"{linecount}. "):
            ordered = False
        linecount += 1
    if ordered:
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH
