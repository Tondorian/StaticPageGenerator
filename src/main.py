from page_gen import generate_pages_recursive, copy_static_files
def main():
    copy_static_files("static", "public")
    generate_pages_recursive("content", "template.html", "public")

main()
