import unittest
from textnode import TextNode, TextType
from htmlnode import HTMLNode

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text Node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text Node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)
    
    def test_neq(self):
        node = TextNode("This is a text Node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text Node", TextType.ITALIC_TEXT)
        self.assertNotEqual(node, node2)

    def test_diff_text_types(self):
        node = TextNode("This is a text Node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text Node", TextType.ITALIC_TEXT)
        self.assertNotEqual(node, node2)

    def test_diff_url_types(self):
        node = TextNode("This is a text Node", TextType.LINK_TEXT, "https://example.com")
        node2 = TextNode("This is a text Node", TextType.LINK_TEXT, "https://example.org")
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text Node", TextType.PLAIN_TEXT)
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, None)
    
    def test_bold(self):
        node = TextNode("This is a text Node", TextType.BOLD_TEXT)
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, "b")

    def test_italic(self):
        node = TextNode("This is a text Node", TextType.ITALIC_TEXT)
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, "i")

    def test_code(self):
        node = TextNode("This is a text Node", TextType.CODE_TEXT)
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, "code")

    def test_link(self):
        node = TextNode("This is a text Node", TextType.LINK_TEXT, "https://example.com")
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.props, {"href": "https://example.com"})
    
    def test_image(self):
        node = TextNode("This is a text Node", TextType.IMAGE_TEXT, "https://example.com/image.png")
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, None)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.props, {"src": "https://example.com/image.png", "alt": "This is a text Node"})
        
if __name__ == '__main__':
    unittest.main()