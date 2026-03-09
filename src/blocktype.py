from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph",
    HEADING = "heading",
    CODE = "code",
    QUOTE = "quote",
    UNORDERED_LIST = "unordered_list",
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block_text):
    if block_text.startswith("#"):
        return BlockType.HEADING
    elif block_text.startswith("```"):
        return BlockType.CODE
    elif block_text.startswith(">"):
        return BlockType.QUOTE
    elif block_text.startswith("- ") or block_text.startswith("* "):
        return BlockType.UNORDERED_LIST
    elif block_text.startswith("1. "):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH
