from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN_TEXT:
            new_nodes.append(node)
            continue
        text_parts = node.text.split(delimiter)
        if len(text_parts) %2 == 0:
            print(text_parts)
            raise ValueError("Invalid number of parts")
        for i, part in enumerate(text_parts):
            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.PLAIN_TEXT))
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
                extracted_images.append(TextNode(parts[0], TextType.PLAIN_TEXT))
            extracted_images.append(TextNode(alt_text, TextType.IMAGE_TEXT, url))
            text = parts[1]
        if text:
            extracted_images.append(TextNode(text, TextType.PLAIN_TEXT))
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
                extracted_links.append(TextNode(parts[0], TextType.PLAIN_TEXT))
            extracted_links.append(TextNode(alt_text, TextType.LINK_TEXT, url))
            text = parts[1]
        if text:
            extracted_links.append(TextNode(text, TextType.PLAIN_TEXT))
    return extracted_links

def text_to_textnodes(text):
    node = TextNode(text, TextType.PLAIN_TEXT)
    node = split_nodes_delimiter([node], "**", TextType.BOLD_TEXT)
    node = split_nodes_delimiter(node, "_", TextType.ITALIC_TEXT)
    node = split_nodes_delimiter(node, "`", TextType.CODE_TEXT)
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