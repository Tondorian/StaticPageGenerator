import unittest
from textnode import TextNode, TextType
from htmlnode import HTMLNode

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text Node", TextType.BOLD)
        node2 = TextNode("This is a text Node", TextType.BOLD)
        self.assertEqual(node, node2)
    
    def test_neq(self):
        node = TextNode("This is a text Node", TextType.BOLD)
        node2 = TextNode("This is a text Node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_diff_text_types(self):
        node = TextNode("This is a text Node", TextType.BOLD)
        node2 = TextNode("This is a text Node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_diff_url_types(self):
        node = TextNode("This is a text Node", TextType.LINK, "https://example.com")
        node2 = TextNode("This is a text Node", TextType.LINK, "https://example.org")
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text Node", TextType.TEXT)
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, None)
    
    def test_bold(self):
        node = TextNode("This is a text Node", TextType.BOLD)
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, "b")

    def test_italic(self):
        node = TextNode("This is a text Node", TextType.ITALIC)
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, "i")

    def test_code(self):
        node = TextNode("This is a text Node", TextType.CODE)
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, "code")

    def test_link(self):
        node = TextNode("This is a text Node", TextType.LINK, "https://example.com")
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, "This is a text Node")
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.props, {"href": "https://example.com"})
    
    def test_image(self):
        node = TextNode("This is a text Node", TextType.IMAGE, "https://example.com/image.png")
        html_node = node.text_node_to_html_node()
        self.assertEqual(html_node.value, None)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.props, {"src": "https://example.com/image.png", "alt": "This is a text Node"})
        
if __name__ == '__main__':
    unittest.main()