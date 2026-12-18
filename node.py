from structures.bst import BST

FILE = "file"
FOLDER = "folder"
SYMLINK = "symlink"

class Node:
    def __init__(self, node_id, name, kind, path, parent, size=0, target_path=None):
        self.id = node_id
        self.name = name
        self.kind = kind
        self.path = path
        self.parent = parent
        self.size = size
        self.target_path = target_path
        self.children = BST() if kind == FOLDER else None
      
