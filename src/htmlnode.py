class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError(
            "Implemented in LeafNode and ParentNode subclasses! Don't create HTMLNodes manually!"
        )

    def props_to_html(self):
        att_list = ""
        if self.props is None:
            return att_list
        for att in self.props:
            att_list += f'{att}="{self.props[att]}" '
        return att_list

    def __repr__(self):
        return f'HTMLNode - Tag="{self.tag}" - Value="{self.value}" - Children="{self.children}" - Props="{self.props}"'
