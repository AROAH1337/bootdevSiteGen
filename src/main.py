import os
import shutil

from funcs import generate_page
from textnode import TextNode, TextType

cwd = os.getcwd()
basedir = os.getcwd()


def initialize(cwd, clean, source="static"):
    src = os.path.join(basedir, "src")
    static = os.path.join(basedir, source, cwd)
    public = os.path.join(basedir, "public", cwd)
    if not os.path.exists(src):
        raise NotADirectoryError("src directory not found!")
    if not os.path.exists(static):
        raise NotADirectoryError(f"{static} not found!")
    if os.path.exists(public) and clean:
        shutil.rmtree(public)
        os.mkdir(path=public, mode=0o777)
    else:
        if not os.path.exists(public):
            os.mkdir(path=public, mode=0o777)
    subdirs = []
    for item in os.listdir(static):
        currentpath = os.path.join(static, item)
        targetpath = os.path.join(public, item)
        if os.path.isfile(currentpath):
            shutil.copy(currentpath, targetpath)
        else:
            subdirs.append(item)
            os.mkdir(targetpath)
    if len(subdirs) > 0:
        for dir in subdirs:
            initialize(dir, False, static)
    else:
        return "Dirs initialized"


def main():
    initialize("", True)
    initialize("", False, "content")
    generate_page("content/index.md", "template.html", "public/index.html")
    generate_page(
        "content/blog/glorfindel/index.md",
        "template.html",
        "public/blog/glorfindel/index.html",
    )
    generate_page(
        "content/blog/majesty/index.md",
        "template.html",
        "public/blog/majesty/index.html",
    )
    generate_page(
        "content/blog/tom/index.md", "template.html", "public/blog/tom/index.html"
    )
    generate_page(
        "content/contact/index.md", "template.html", "public/contact/index.html"
    )


main()
