
class BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.visited = 0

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
        self.visited = 0
        current = self.root

        while current is not None:
            self.visited += 1

            if key == current.key:
                return current.value

            elif key < current.key:
                current = current.left

            else:
                current = current.right

        return None

    def inorder(self):
        result, stack, node = [], [], self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            result.append(node.key)
            node = node.right
        return result

    def delete(self, key):
        parent = None
        current = self.root

        while current is not None and current.key != key:
            parent = current

            if key < current.key:
                current = current.left
            else:
                current = current.right

        if current is None:
            return False

        if current.left is not None and current.right is not None:
            successor_parent = current
            successor = current.right

            while successor.left is not None:
                successor_parent = successor
                successor = successor.left

            current.key = successor.key
            current.value = successor.value

            parent = successor_parent
            current = successor

        if current.left is not None:
            child = current.left
        else:
            child = current.right

        if parent is None:
            self.root = child

        elif parent.left is current:
            parent.left = child

        else:
            parent.right = child

        return True

    def height(self):
        if self.root is None:
            return -1

        stack = [(self.root, 0)]
        max_height = 0

        while stack:
            node, depth = stack.pop()

            if depth > max_height:
                max_height = depth

            if node.left is not None:
                stack.append((node.left, depth + 1))

            if node.right is not None:
                stack.append((node.right, depth + 1))

        return max_height
