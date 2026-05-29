import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(text):
    print(text)
    if re.findall(r"^#{1,6} ", text) != []:
        return BlockType.HEADING
    if re.findall(rf"^`{3}\s.*?`{3}", text) != []:
        return BlockType.CODE
    if len(re.findall(r"^\>", text)) == len(re.findall(r"[\r,\n]", text)) - 1:
        return BlockType.QUOTE
    if len(re.findall(r"^- ", text)) == len(re.findall(r"[\r,\n]", text)) - 1:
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
