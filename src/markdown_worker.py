from textnode import TextNode, TextType, text_node_to_html_node
from blocktype import BlockType, block_to_block_type
from leafnode import LeafNode
from parentnode import ParentNode
import re

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        text_parts = node.text.split(delimiter)
        if len(text_parts) %2 == 0:
            print(text_parts)
            raise ValueError("Invalid number of parts")
        for i, part in enumerate(text_parts):
            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                new_nodes.append(TextNode(part, text_type))
    return new_nodes

def extract_markdown_images(text):
    return re.findall(r'!\[([^\]]+)\]\(([^)]+)\)', text)

def extract_markdown_links(text):
    return re.findall(r'\[([^\]]+)\]\(([^)]+)\)', text)

def split_nodes_image(old_nodes):
    extracted_images = []
    for node in old_nodes:
        images = extract_markdown_images(node.text)
        if not images:
            extracted_images.append(node)
            continue
        text = node.text
        for image in images:
            alt_text, url = image
            parts = text.split(f"![{alt_text}]({url})", 1)
            if parts[0] != "":
                extracted_images.append(TextNode(parts[0], TextType.TEXT))
            extracted_images.append(TextNode(alt_text, TextType.IMAGE, url))
            text = parts[1]
        if text:
            extracted_images.append(TextNode(text, TextType.TEXT))
    return extracted_images

def split_nodes_link(old_nodes):
    extracted_links = []
    for node in old_nodes:
        node_text = []
        links = extract_markdown_links(node.text)
        if not links:
            extracted_links.append(node)
            continue
        text = node.text
        for link in links:
            alt_text, url = link
            parts = text.split(f"[{alt_text}]({url})", 1)
            if parts[0] != "":
                extracted_links.append(TextNode(parts[0], TextType.TEXT))
            extracted_links.append(TextNode(alt_text, TextType.LINK, url))
            text = parts[1]
        if text:
            extracted_links.append(TextNode(text, TextType.TEXT))
    return extracted_links

def text_to_textnodes(text):
    node = TextNode(text, TextType.TEXT)
    node = split_nodes_delimiter([node], "**", TextType.BOLD)
    node = split_nodes_delimiter(node, "_", TextType.ITALIC)
    node = split_nodes_delimiter(node, "`", TextType.CODE)
    node = split_nodes_image(node)
    node = split_nodes_link(node)
    return node


def markdown_to_blocks(text):
    paragraphs = text.split("\n\n")
    result = []
    for paragraph in paragraphs:
        lines = paragraph.strip("\n ")
        result.append(lines)
    return result

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = [text_node.text_node_to_html_node() for text_node in text_nodes]
    return html_nodes 

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        html_node = block_to_html_node(block)
        children.append(html_node)
    return ParentNode("div", children, None)

def block_to_html_node(block):
    block_type = block_to_block_type(block)
    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)
    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)
    if block_type == BlockType.CODE:
        return code_to_html_node(block)
    if block_type == BlockType.OLIST:
        return olist_to_html_node(block)
    if block_type == BlockType.ULIST:
        return ulist_to_html_node(block)
    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)
    raise ValueError("invalid block type")


def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    children = []
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)
    return children


def paragraph_to_html_node(block):
    lines = block.split("\n")
    paragraph = " ".join(lines)
    children = text_to_children(paragraph)
    return ParentNode("p", children)


def heading_to_html_node(block):
    level = 0
    for char in block:
        if char == "#":
            level += 1
        else:
            break
    if level + 1 >= len(block):
        raise ValueError(f"invalid heading level: {level}")
    text = block[level + 1 :]
    children = text_to_children(text)
    return ParentNode(f"h{level}", children)


def code_to_html_node(block):
    if not block.startswith("```") or not block.endswith("```"):
        raise ValueError("invalid code block")
    text = block[4:-3]
    raw_text_node = TextNode(text, TextType.TEXT)
    child = text_node_to_html_node(raw_text_node)
    code = ParentNode("code", [child])
    return ParentNode("pre", [code])


def olist_to_html_node(block):
    items = block.split("\n")
    html_items = []
    for item in items:
        parts = item.split(". ", 1)
        text = parts[1]
        children = text_to_children(text)
        html_items.append(ParentNode("li", children))
    return ParentNode("ol", html_items)


def ulist_to_html_node(block):
    items = block.split("\n")
    html_items = []
    for item in items:
        text = item[2:]
        children = text_to_children(text)
        html_items.append(ParentNode("li", children))
    return ParentNode("ul", html_items)


def quote_to_html_node(block):
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        if not line.startswith(">"):
            raise ValueError("invalid quote block")
        new_lines.append(line.lstrip(">").strip())
    content = " ".join(new_lines)
    children = text_to_children(content)
    return ParentNode("blockquote", children)