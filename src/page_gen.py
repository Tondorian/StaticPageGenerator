import os
import shutil

from markdown_blocks import markdown_to_html_node

def copy_static_files(source_dir, target_dir):
    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)
    files = os.listdir(source_dir)
    os.mkdir(target_dir) 
    for file in files:
        if os.path.isfile(os.path.join(source_dir, file)):
            shutil.copy(os.path.join(source_dir, file), os.path.join(target_dir, file))
        else:
            copy_static_files(os.path.join(source_dir, file), os.path.join(target_dir, file))

def extract_title(markdown):
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:]

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path}  to {dest_path} using template {template_path}")
    template = ""
    md = ""
    with open(from_path, "r") as md_file:
        md = md_file.read()
    with open(template_path, "r") as template_file:
        template = template_file.read()
    html = markdown_to_html_node(md).to_html()
    title = extract_title(md)
    template = template.replace("{{ Content }}", html)
    template = template.replace("{{ Title }}", title)
    tepmlate = template.replace("href=/", f"href={basepath}")
    tepmlate = template.replace("src=/", f"src={basepath}")
    if not os.path.exists(os.path.dirname(dest_path)):
        os.makedirs(os.path.dirname(dest_path))
    with open(dest_path, "w") as dest_file:
        dest_file.write(template)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    files = os.listdir(dir_path_content)
    for file in files:
        if os.path.isfile(os.path.join(dir_path_content, file)):
            generate_page(os.path.join(dir_path_content, file), template_path, os.path.join(dest_dir_path, file.replace(".md", ".html")), basepath)
        else:
            generate_pages_recursive(os.path.join(dir_path_content, file), template_path, os.path.join(dest_dir_path, file), basepath)