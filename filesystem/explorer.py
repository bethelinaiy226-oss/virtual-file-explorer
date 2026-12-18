from structures.btree import BTree
from structures.graph import DirectedGraph
from structures.hash_table import HashTable
from node import Node, FILE, FOLDER, SYMLINK

EDGE_CONTAIN = "CONTAINMENT"
EDGE_LINK = "SYMLINK"

class FileSystem:
    def __init__(self, btree_order=16):
        self.graph = DirectedGraph()
        self.path_table = HashTable()
        self.size_index = BTree(order=btree_order)
        self._nodes = []

        root_id = self.graph.add_node("/", "FOLDER")
        self.root = Node(root_id, "/", FOLDER, "/", None)
        self._nodes.append(self.root)
        self.path_table.put("/", self.root)
        self.cwd = self.root

    @property
    def current_path(self):
        return self.cwd.path

    def _normalize_path(self, path):
        """Ubah path relatif/absolut menjadi full path."""
        if not isinstance(path, str) or not path:
            raise ValueError("Path tidak boleh kosong")

        parts = []
        if not path.startswith("/"):
            for comp in self.cwd.path.split("/"):
                if comp != "":
                    parts.append(comp)

        for comp in path.split("/"):
            if comp == "" or comp == ".":
                continue
            if comp == "..":
                if parts:
                    parts.pop()
            else:
                parts.append(comp)

        return "/" + "/".join(parts)

    @staticmethod
    def _child_path(parent, name):
        return "/" + name if parent.path == "/" else parent.path + "/" + name

    @staticmethod
    def _validate_name(name, label):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Nama %s tidak boleh kosong" % label)
        if name in (".", "..") or "/" in name or "\\" in name:
            raise ValueError("Nama %s tidak valid" % label)

    def _require_node(self, path):
        """Cari Node lewat hash table. FileNotFoundError jika tidak ada."""
        full_path = self._normalize_path(path)
        node = self.path_table.get(full_path)
        if node is None:
            raise FileNotFoundError("Tidak ditemukan: " + full_path)
        return node

    def _link_target_id(self, link):
        for target_id, edge_type in self.graph.get_neighbors(link.id):
            if edge_type == EDGE_LINK:
                return target_id
        return None

    def _resolve(self, node):
        """Ikuti rantai symlink. Return Node akhir (non-link), atau None jika link putus."""
        steps = 0
        while node is not None and node.kind == SYMLINK:
            if self.graph.is_broken_link(node.id):
                return None
            target_id = self._link_target_id(node)
            node = self._nodes[target_id] if target_id is not None else None
            steps += 1
            if steps > len(self._nodes):
                return None
        return node

    def _require_folder(self, path):
        node = self._require_node(path)
        target = self._resolve(node)
        if target is None:
            raise FileNotFoundError("Symbolic link putus: " + node.path)
        if target.kind != FOLDER:
            raise NotADirectoryError("Path bukan direktori: " + target.path)
        return target

    def _create(self, kind, name, size=0, target_path=None):
        parent = self.cwd
        full_path = self._child_path(parent, name)

        if self.path_table.contains(full_path):
            raise FileExistsError("Nama tersebut sudah digunakan")

        node_id = self.graph.add_node(name, kind)
        node = Node(node_id, name, kind, full_path, parent, size, target_path)

        if not self.graph.add_edge(parent.id, node_id, EDGE_CONTAIN):
            self.graph.remove_node(node_id)
            raise RuntimeError("Gagal menghubungkan node ke Graph")

        self._nodes.append(node)
        parent.children.insert(name, node)
        self.path_table.put(full_path, node)
        return node

    def mkdir(self, name):
        self._validate_name(name, "folder")
        self._create(FOLDER, name)
        return True

    def touch(self, name, size=0):
        self._validate_name(name, "file")
        if not isinstance(size, int) or isinstance(size, bool) or size < 0:
            raise ValueError("Ukuran file harus berupa bilangan bulat nonnegatif")

        node = self._create(FILE, name, size=size)
        self.size_index.insert(size, node.id)
        return True

    def ln(self, target, link_name):
        self._validate_name(link_name, "symbolic link")
        target_node = self._require_node(target)

        link = self._create(SYMLINK, link_name, target_path=target_node.path)
        if not self.graph.add_edge(link.id, target_node.id, EDGE_LINK):
            self._remove_node(link)
            raise RuntimeError("Gagal menghubungkan symlink dengan target")
        return True

    def cd(self, path):
        self.cwd = self._require_folder(path)
        return True

    def describe(self, node):
        if node.kind == FOLDER:
            return node.name + "/"
        if node.kind == FILE:
            return "%s (%d)" % (node.name, node.size)
        text = "%s -> %s" % (node.name, node.target_path)
        if self._resolve(node) is None:
            text += " [broken]"
        return text

    def ls(self, path=None):
        """Isi folder, urut nama."""
        folder = self.cwd if path is None else self._require_folder(path)
        return [self.describe(node) for _, node in folder.children.items()]

    def stat(self, path):
        """Lookup lewat hash table, return list baris informasi."""
        node = self._require_node(path)
        lines = [
            "Path : " + node.path,
            "Nama : " + node.name,
            "Tipe : " + node.kind,
            "ID   : %d" % node.id,
        ]
        if node.kind == FILE:
            lines.append("Size : %d" % node.size)
        elif node.kind == FOLDER:
            lines.append("Isi  : %d item" % len(node.children))
        else:
            status = "broken" if self._resolve(node) is None else "ok"
            lines.append("Target: %s (%s)" % (node.target_path, status))
        return lines

    def tree(self, path=None, follow_links=False):
        start = self.cwd if path is None else self._require_folder(path)
        lines = [start.path]
        self._walk(start, "", [start.id], follow_links, lines)
        return "\n".join(lines)

    def _walk(self, folder, prefix, ancestors, follow_links, lines):
        """ancestors = ID folder pada jalur saat ini."""
        entries = folder.children.items()
        for index in range(len(entries)):
            node = entries[index][1]
            is_last = index == len(entries) - 1
            connector = "`-- " if is_last else "|-- "
            child_prefix = prefix + ("    " if is_last else "|   ")

            descend = None
            if node.kind == FOLDER:
                descend = node
            elif node.kind == SYMLINK and follow_links:
                target = self._resolve(node)
                if target is not None and target.kind == FOLDER:
                    descend = target

            suffix = ""
            if descend is not None and descend.id in ancestors:
                suffix = " [cycle]"
                descend = None

            lines.append(prefix + connector + self.describe(node) + suffix)

            if descend is not None:
                self._walk(descend, child_prefix, ancestors + [descend.id],
                           follow_links, lines)

    def find_by_size(self, low, high):
        """Range search inklusif di B-tree. Return."""
        for value in (low, high):
            if not isinstance(value, int) or isinstance(value, bool):
                raise ValueError("Batas ukuran harus bilangan bulat")
        if low > high:
            raise ValueError("Batas bawah tidak boleh lebih besar dari batas atas")

        hits = self.size_index.range_search(low, high)
        visited = self.size_index.last_visited

        lines = []
        for size, node_id in hits:
            node = self._nodes[node_id]
            if node is not None:
                lines.append("%s (%d)" % (node.path, size))
        return lines, visited

    def rm(self, path):
        """Hapus file, symbolic link, atau folder kosong, semua index diperbarui."""
        full_path = self._normalize_path(path)
        if full_path == "/":
            raise ValueError("Root filesystem tidak boleh dihapus")

        node = self.path_table.get(full_path)
        if node is None:
            raise FileNotFoundError("File atau folder tidak ditemukan")

        if node.kind == FOLDER and not node.children.is_empty():
            raise ValueError("Folder tidak kosong, hapus isinya terlebih dahulu")

        self._remove_node(node)
        if self.cwd is node:
            self.cwd = node.parent

    def _remove_node(self, node):
        node.parent.children.delete(node.name)
        self.path_table.delete(node.path)
        if node.kind == FILE:
            self.size_index.delete(node.size, node.id)
        self.graph.remove_node(node.id)
        self._nodes[node.id] = None

    def check_consistency(self):
        problems = []
        live = 0
        files = 0

        for node in self._nodes:
            if node is None:
                continue
            live += 1

            if self.path_table.get(node.path) is not node:
                problems.append("hash table tidak cocok: " + node.path)
            if not self.graph._is_valid_active_node(node.id):
                problems.append("vertex tidak aktif di graph: " + node.path)

            if node.parent is not None:
                if node.parent.children.search(node.name) is not node:
                    problems.append("BST induk tidak cocok: " + node.path)
                if (node.id, EDGE_CONTAIN) not in self.graph.get_neighbors(node.parent.id):
                    problems.append("edge containment hilang: " + node.path)

            if node.kind == FILE:
                files += 1
                if not self.size_index.contains(node.size, node.id):
                    problems.append("B-tree tidak punya: " + node.path)
            elif node.kind == FOLDER:
                contained = 0
                for _, edge_type in self.graph.get_neighbors(node.id):
                    if edge_type == EDGE_CONTAIN:
                        contained += 1
                if contained != len(node.children):
                    problems.append("isi BST != edge graph: " + node.path)
            else:
                if self._link_target_id(node) is None:
                    problems.append("edge symlink hilang: " + node.path)

        if len(self.path_table) != live:
            problems.append("jumlah hash table %d != node hidup %d" % (len(self.path_table), live))
        if len(self.size_index) != files:
            problems.append("jumlah B-tree %d != file hidup %d" % (len(self.size_index), files))
        if len(self.graph.traverse(self.root.id)) != live:
            problems.append("ada node yang tidak terjangkau dari root di graph")
        return problems
