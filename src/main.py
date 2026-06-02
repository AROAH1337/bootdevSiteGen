import os
import shutil

from textnode import TextNode, TextType

cwd = os.getcwd()
basedir = os.getcwd()


def initialize(cwd, clean):
    src = os.path.join(basedir, "src")
    static = os.path.join(basedir, "static", cwd)
    public = os.path.join(basedir, "public", cwd)
    if not os.path.exists(src):
        raise NotADirectoryError("src directory not found!")
    if not os.path.exists(static):
        raise NotADirectoryError("static directory not found!")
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
            initialize(dir, False)
    else:
        return "Dirs initialized"


def main():
    initialize("", True)
    type = TextType(TextType.LINK)
    node = TextNode(
        text="This is some anchor text", text_type=type, url="https://www.boot.dev"
    )


main()
