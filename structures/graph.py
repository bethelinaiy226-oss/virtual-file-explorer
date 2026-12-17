class DirectedGraph:
    VALID_NODE_TYPES = ("folder", "file", "symlink")
    VALID_EDGE_TYPES = ("CONTAINMENT", "SYMLINK")

    def __init__(self):
        self.adjacency_list = []
        self.node_names = []
        self.node_types = []
        self.active = []
        self.broken_links = []

    def add_node(self, name, node_type):
        if node_type not in self.VALID_NODE_TYPES:
            raise ValueError("Tipe node tidak valid")

        if not isinstance(name, str) or not name:
            raise ValueError("Nama node harus berupa string tidak kosong")

        node_id = len(self.adjacency_list)

        self.adjacency_list.append([])
        self.node_names.append(name)
        self.node_types.append(node_type)
        self.active.append(True)

        return node_id

    def add_edge(self, source, target, edge_type):
        if edge_type not in self.VALID_EDGE_TYPES:
            raise ValueError("Tipe edge tidak valid")

        if not self._is_valid_active_node(source):
            return False

        if not self._is_valid_active_node(target):
            return False

        if edge_type == "CONTAINMENT" and self.node_types[source] != "folder":
            return False

        if edge_type == "SYMLINK" and self.node_types[source] != "symlink":
            return False

        edge = (target, edge_type)

        if edge in self.adjacency_list[source]:
            return False

        self.adjacency_list[source].append(edge)
        return True

    def get_neighbors(self, node_id):
        if not self._is_valid_active_node(node_id):
            return []

        return self.adjacency_list[node_id].copy()

    def remove_node(self, node_id):
        if not self._is_valid_active_node(node_id):
            return False

        self.active[node_id] = False

        for source in range(len(self.adjacency_list)):
            if source == node_id:
                continue

            self.adjacency_list[source] = [
                edge
                for edge in self.adjacency_list[source]
                if not (edge[0] == node_id and edge[1] == "CONTAINMENT")
            ]

        self.adjacency_list[node_id] = []

        return True

    def traverse(self, start_id, follow_links=False):
        self.broken_links = []

        if not self._is_valid_active_node(start_id):
            return []

        visited = []
        stack = [start_id]

        while stack:
            current = stack.pop()

            if current in visited or not self.active[current]:
                continue

            visited.append(current)

            for target, edge_type in reversed(self.adjacency_list[current]):
                if edge_type == "SYMLINK" and not follow_links:
                    continue

                if not self.active[target]:
                    if edge_type == "SYMLINK":
                        broken = (current, target)
                        if broken not in self.broken_links:
                            self.broken_links.append(broken)
                    continue

                if target not in visited:
                    stack.append(target)

        return visited

    def is_broken_link(self, node_id):
        if not self._is_valid_active_node(node_id):
            return False

        if self.node_types[node_id] != "symlink":
            return False

        for target, edge_type in self.adjacency_list[node_id]:
            if edge_type == "SYMLINK" and not self.active[target]:
                return True

        return False

    def _is_valid_active_node(self, node_id):
        return (
            isinstance(node_id, int)
            and not isinstance(node_id, bool)
            and 0 <= node_id < len(self.active)
            and self.active[node_id]
        )
    