from htmlnode import HTMLNode


class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__()
        self.tag = tag
        self.value = value
        self.props = props

    def to_html(self):
        if self.value is None:
            raise ValueError("Leaf nodes must have a value!")
        if self.tag is None:
            return self.value
        proplist = " "
        proplist += self.props_to_html()
        if proplist == " ":
            proplist = ""
        return f"<{self.tag}{proplist}>{self.value}</{self.tag}>"

    def __repr__(self):
        return (
            f'LeafNode - Tag="{self.tag}" - Value="{self.value}" - Props="{self.props}"'
        )
