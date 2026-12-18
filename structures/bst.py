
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
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self.root is None

    def insert(self, key, value):
        self.visited = 0
        new_node = BSTNode(key, value)

        if self.root is None:
            self.root = new_node
            self._size += 1
            return True

        current = self.root

        while True:
            self.visited += 1
            
            if key == current.key:
                return False

            elif key < current.key:
                if current.left is None:
                    current.left = new_node
                    self._size += 1
                    return True
                current = current.left

            else:
                if current.right is None:
                    current.right = new_node
                    self._size += 1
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

    def _inorder_nodes(self):
        result, stack, current = [], [], self.root
        
        while stack or current is not None:
            while current is not None:
                stack.append(current)
                current = current.left
                
            current = stack.pop()
            result.append(current)
            current = current.right
        return result

    def inorder(self):
        return [node.key for node in self._inorder_nodes()]

    def items(self):
        return [(node.key, node.value) for node in self._inorder_nodes()]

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
            
        self._size -= 1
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
