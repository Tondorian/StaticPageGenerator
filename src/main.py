from page_gen import generate_pages_recursive, copy_static_files
import sys

def main():
    basepath = "/"
    if len(sys.argv) == 2:
        basepath = sys.argv[1]
    copy_static_files("static", basepath)
    generate_pages_recursive("content", "template.html", basepath, basepath)

main()
