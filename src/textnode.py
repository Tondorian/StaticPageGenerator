from enum import Enum
from leafnode import LeafNode

class TextType(Enum):
    TEXT = "plain",
    BOLD = "bold",
    ITALIC = "italic",
    CODE = "code",
    LINK = "link",
    IMAGE = "image",

class TextNode:
    def __init__(self, text, text_type: TextType, url = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def text_node_to_html_node(self):
        if self.text_type == TextType.TEXT:
            return LeafNode(None, self.text)
        elif self.text_type == TextType.BOLD:
            return LeafNode("b", self.text)
        elif self.text_type == TextType.ITALIC:
            return LeafNode("i", self.text)
        elif self.text_type == TextType.CODE:
            return LeafNode("code", self.text)
        elif self.text_type == TextType.LINK:
            if self.url is None:
                raise ValueError("URL must be provided for link text")
            return LeafNode("a", self.text, {"href": self.url})
        elif self.text_type == TextType.IMAGE:
            if self.url is None:
                raise ValueError("URL must be provided for image text")
            return LeafNode("img", None, {"src": self.url, "alt": self.text})
        else:
            raise NotImplementedError(f"Text type {self.text_type} not implemented yet")
    
    def __eq__(self, other):
        if not isinstance(other, TextNode):
            return False
        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

    def __repr__(self):
        return f'TextNode(text={self.text}, text_type={self.text_type.value}, url={self.url})'