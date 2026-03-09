from textnode import TextNode, TextType
from markdown_worker import markdown_to_blocks
def main():
    md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
 """
    new_nodes = markdown_to_blocks(md)
    print(new_nodes)


main()
