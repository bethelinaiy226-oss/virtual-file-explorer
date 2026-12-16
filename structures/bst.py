
class BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key, value):
        new_node = BSTNode(key, value)

        if self.root is None:
            self.root = new_node
            return True

        current = self.root

        while True:
            if key == current.key:
                return False

            elif key < current.key:
                if current.left is None:
                    current.left = new_node
                    return True
                current = current.left

            else:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right

    def search(self, key):
        current = self.root

        while current is not None:
            if key == current.key:
                return current.value

            elif key < current.key:
                current = current.left

            else:
                current = current.right

        return None
    
    def inorder(self):
        result = []

        def traverse(node):
            if node is None:
                return

            traverse(node.left)
            result.append(node.key)
            traverse(node.right)

        traverse(self.root)
        return result

