
class _Entry:
    def __init__(self, key):
        self.key = key
        self.deleted = False


class _BTreeNode:
    def __init__(self, leaf):
        self.leaf = leaf
        self.entries = []
        self.children = []


class BTree:
    def __init__(self, order=3):
        if order < 3:
            raise ValueError("order minimal 3")

        self.order = order
        self.max_keys = order - 1
        self.root = _BTreeNode(leaf=True)
        self.last_visited = 0
        self._live_count = 0

    def __len__(self):
        return self._live_count

    # Insert
    def insert(self, size, node_id):
        entry = _Entry((size, node_id))
        result = self._insert(self.root, entry)

        if result is not None:
            median, right = result
            new_root = _BTreeNode(leaf=False)
            new_root.entries = [median]
            new_root.children = [self.root, right]
            self.root = new_root

    def _insert(self, node, entry):
        i = 0

        while i < len(node.entries) and node.entries[i].key < entry.key:
            i += 1

        if i < len(node.entries) and node.entries[i].key == entry.key:
            if node.entries[i].deleted:
                node.entries[i].deleted = False
                self._live_count += 1
            return None

        if node.leaf:
            node.entries.insert(i, entry)
            self._live_count += 1
        else:
            result = self._insert(node.children[i], entry)

            if result is not None:
                median, right = result
                node.entries.insert(i, median)
                node.children.insert(i + 1, right)

        if len(node.entries) > self.max_keys:
            return self._split(node)

        return None

    def _split(self, node):
        mid = len(node.entries) // 2
        median = node.entries[mid]

        right = _BTreeNode(leaf=node.leaf)
        right.entries = node.entries[mid + 1:]
        node.entries = node.entries[:mid]

        if not node.leaf:
            right.children = node.children[mid + 1:]
            node.children = node.children[:mid + 1]

        return median, right

    # Search dan lazy deletion
    def _find_entry(self, size, node_id):
        key = (size, node_id)
        node = self.root
        self.last_visited = 0

        while node is not None:
            self.last_visited += 1
            i = 0

            while i < len(node.entries) and node.entries[i].key < key:
                i += 1

            if i < len(node.entries) and node.entries[i].key == key:
                return node.entries[i]

            node = None if node.leaf else node.children[i]

        return None

    def contains(self, size, node_id):
        entry = self._find_entry(size, node_id)
        return entry is not None and not entry.deleted

    def delete(self, size, node_id):
        entry = self._find_entry(size, node_id)

        if entry is None or entry.deleted:
            return False

        entry.deleted = True
        self._live_count -= 1
        return True

    # Range search
    def range_search(self, low, high):
        self.last_visited = 0
        result = []

        if low <= high:
            self._range(self.root, low, high, result)

        return result

    def _range(self, node, low, high, out):
        self.last_visited += 1

        for i, entry in enumerate(node.entries):
            size = entry.key[0]

            if not node.leaf and size >= low:
                self._range(node.children[i], low, high, out)

            if size > high:
                return

            if size >= low and not entry.deleted:
                out.append(entry.key)

        if not node.leaf:
            self._range(node.children[-1], low, high, out)

    # Helper untuk tes
    def height(self):
        h, node = 1, self.root

        while not node.leaf:
            node = node.children[0]
            h += 1

        return h

    def node_count(self):
        count = 0
        stack = [self.root]

        while stack:
            node = stack.pop()
            count += 1
            stack.extend(node.children)

        return count

    def validate(self):
        min_keys = (self.order + 1) // 2 - 1
        leaf_depths = []

        def check(node, depth, lo, hi, is_root):
            keys = [e.key for e in node.entries]

            assert keys == sorted(keys)
            assert len(keys) <= self.max_keys

            if not is_root:
                assert len(keys) >= min_keys

            for k in keys:
                assert lo is None or k > lo
                assert hi is None or k < hi

            if node.leaf:
                assert node.children == []
                leaf_depths.append(depth)
            else:
                assert len(node.children) == len(keys) + 1

                bounds = [lo] + keys + [hi]

                for i, child in enumerate(node.children):
                    check(
                        child,
                        depth + 1,
                        bounds[i],
                        bounds[i + 1],
                        False
                    )

        check(self.root, 1, None, None, True)

        for depth in leaf_depths:
            assert depth == leaf_depths[0]
