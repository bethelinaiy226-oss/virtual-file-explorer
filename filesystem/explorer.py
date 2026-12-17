import os

from structures.bst import BST
from structures.btree import BTree
from structures.graph import DirectedGraph
from structures.hash_table import HashTable


class FileSystem:
    def __init__(self):
        self.graph = DirectedGraph()
        self.path_table = HashTable()
        self.size_index = BTree(order=3)
        self.file_sizes = {}
        self.directory_trees = {}

        root_id = self.graph.add_node("/", "folder")
        self.path_table.put("/", root_id)
        self.directory_trees[root_id] = BST()
        self.current_path = "/"

    def _normalize_path(self, path):
        """Mengubah path menjadi format absolut yang konsisten."""
        if not isinstance(path, str) or not path:
            raise ValueError("Path tidak boleh kosong")

        if not path.startswith("/"):
            path = os.path.join(self.current_path, path)

        return os.path.normpath(path).replace("\\", "/")

    def _get_node_id(self, path):
        """Mengambil ID node berdasarkan full path."""
        path = self._normalize_path(path)
        return self.path_table.get(path)

    def _get_parent_path(self, path):
        """Mengambil path direktori induk."""
        path = self._normalize_path(path)

        if path == "/":
            return None

        parent = os.path.dirname(path)
        return parent if parent else "/"

    def _get_name(self, path):
        """Mengambil nama file atau folder dari path."""
        path = self._normalize_path(path)

        if path == "/":
            return "/"

        return os.path.basename(path)

    def _get_children_tree(self, folder_id):
        """Mengambil BST milik suatu folder."""
        return self.directory_trees.get(folder_id)

    def _is_folder(self, node_id):
        """Memeriksa apakah node merupakan folder aktif."""
        return (
            self.graph._is_valid_active_node(node_id)
            and self.graph.node_types[node_id] == "folder"
        )

    def mkdir(self, name):
        """Membuat folder baru di direktori aktif."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Nama folder tidak boleh kosong")

        if name in (".", "..") or "/" in name or "\\" in name:
            raise ValueError("Nama folder tidak valid")

        parent_id = self._get_node_id(self.current_path)

        if not self._is_folder(parent_id):
            raise ValueError("Direktori aktif tidak valid")

        full_path = self._normalize_path(name)

        if self.path_table.contains(full_path):
            raise FileExistsError("Nama tersebut sudah digunakan")

        folder_id = self.graph.add_node(name, "folder")

        if not self.graph.add_edge(parent_id, folder_id, "CONTAINMENT"):
            self.graph.remove_node(folder_id)
            raise RuntimeError("Gagal menghubungkan folder ke Graph")

        parent_tree = self._get_children_tree(parent_id)
        if not parent_tree.insert(name, folder_id):
            self.graph.remove_node(folder_id)
            raise RuntimeError("Gagal memasukkan folder ke BST")

        self.path_table.put(full_path, folder_id)
        self.directory_trees[folder_id] = BST()

        return True

    def touch(self, name, size=0):
        """Membuat file baru dengan ukuran tertentu."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Nama file tidak boleh kosong")

        if name in (".", "..") or "/" in name or "\\" in name:
            raise ValueError("Nama file tidak valid")

        if not isinstance(size, int) or isinstance(size, bool) or size < 0:
            raise ValueError("Ukuran file harus berupa bilangan bulat nonnegatif")

        parent_id = self._get_node_id(self.current_path)

        if not self._is_folder(parent_id):
            raise ValueError("Direktori aktif tidak valid")

        full_path = self._normalize_path(name)

        if self.path_table.contains(full_path):
            raise FileExistsError("Nama tersebut sudah digunakan")

        file_id = self.graph.add_node(name, "file")

        if not self.graph.add_edge(parent_id, file_id, "CONTAINMENT"):
            self.graph.remove_node(file_id)
            raise RuntimeError("Gagal menghubungkan file ke Graph")

        parent_tree = self._get_children_tree(parent_id)
        if not parent_tree.insert(name, file_id):
            self.graph.remove_node(file_id)
            raise RuntimeError("Gagal memasukkan file ke BST")

        self.path_table.put(full_path, file_id)
        self.size_index.insert(size, file_id)
        self.file_sizes[file_id] = size

        return True

    def cd(self, path):
        """Berpindah ke direktori lain."""
        target_path = self._normalize_path(path)

        if target_path == self.current_path:
            return True

        node_id = self._get_node_id(target_path)

        if node_id is None:
            raise FileNotFoundError("Direktori tidak ditemukan")

        if not self._is_folder(node_id):
            raise NotADirectoryError("Path bukan direktori")

        self.current_path = target_path
        return True

    def ls(self):
        """Menampilkan isi direktori aktif berdasarkan urutan BST."""
        folder_id = self._get_node_id(self.current_path)

        if not self._is_folder(folder_id):
            raise NotADirectoryError("Direktori aktif tidak valid")

        children_tree = self._get_children_tree(folder_id)

        if children_tree is None:
            return []

        return children_tree.inorder()

    def ln(self, target, link_name):
        """Membuat symbolic link menuju file atau folder yang sudah ada."""
        if not isinstance(link_name, str) or not link_name.strip():
            raise ValueError("Nama symbolic link tidak boleh kosong")

        if (
            link_name in (".", "..")
            or "/" in link_name
            or "\\" in link_name
        ):
            raise ValueError("Nama symbolic link tidak valid")

        target_path = self._normalize_path(target)
        target_id = self.path_table.get(target_path)

        if target_id is None:
            raise FileNotFoundError("Target symbolic link tidak ditemukan")

        if not self.graph._is_valid_active_node(target_id):
            raise FileNotFoundError("Target symbolic link sudah tidak aktif")

        parent_id = self._get_node_id(self.current_path)

        if not self._is_folder(parent_id):
            raise NotADirectoryError("Direktori aktif tidak valid")

        link_path = self._normalize_path(link_name)

        if self.path_table.contains(link_path):
            raise FileExistsError("Nama tersebut sudah digunakan")

        link_id = self.graph.add_node(link_name, "symlink")

        if not self.graph.add_edge(parent_id, link_id, "CONTAINMENT"):
            self.graph.remove_node(link_id)
            raise RuntimeError("Gagal menghubungkan symlink ke folder")

        parent_tree = self._get_children_tree(parent_id)

        if not parent_tree.insert(link_name, link_id):
            self.graph.remove_node(link_id)
            raise RuntimeError("Gagal memasukkan symlink ke BST")

        if not self.graph.add_edge(link_id, target_id, "SYMLINK"):
            parent_tree.delete(link_name)
            self.graph.remove_node(link_id)
            raise RuntimeError("Gagal menghubungkan symlink dengan target")

        self.path_table.put(link_path, link_id)

        return True

    def _remove_node_recursive(self, path, node_id):
        """Menghapus node dan seluruh turunannya dari filesystem."""
        node_type = self.graph.node_types[node_id]
        name = self._get_name(path)

        if node_type == "folder":
            children_tree = self.directory_trees.get(node_id)
            if children_tree is not None:
                child_names = children_tree.inorder()
                for child_name in child_names:
                    child_id = children_tree.search(child_name)
                    if child_id is not None:
                        child_path = self._normalize_path(
                            os.path.join(path, child_name)
                        )
                        self._remove_node_recursive(
                            child_path, child_id
                        )

        if node_type == "file":
            size = self.file_sizes.pop(node_id, None)
            if size is not None:
                self.size_index.delete(size, node_id)

        parent_path = self._get_parent_path(path)
        if parent_path is not None:
            parent_id = self.path_table.get(parent_path)
            if parent_id is not None:
                parent_tree = self.directory_trees.get(parent_id)
                if parent_tree is not None:
                    parent_tree.delete(name)

        self.path_table.delete(path)
        self.directory_trees.pop(node_id, None)
        self.graph.remove_node(node_id)

    def rm(self, path):
        """Menghapus file, folder, atau symbolic link."""
        full_path = self._normalize_path(path)

        if full_path == "/":
            raise ValueError("Root filesystem tidak boleh dihapus")

        node_id = self.path_table.get(full_path)

        if node_id is None:
            raise FileNotFoundError("File atau folder tidak ditemukan")

        if not self.graph._is_valid_active_node(node_id):
            raise FileNotFoundError("Node sudah tidak aktif")

        parent_path = self._get_parent_path(full_path)
        self._remove_node_recursive(full_path, node_id)
        if (
            self.current_path == full_path
            or self.current_path.startswith(full_path.rstrip("/") + "/")
        ):
            self.current_path = parent_path or "/"
        return True

    def _get_path_by_id(self, node_id):
        """Mencari full path berdasarkan node ID."""
        for path in self.path_table.keys():
            if self.path_table.get(path) == node_id:
                return path
        return None

    def tree(self, path=None, follow_links=False):
        """Menampilkan struktur hierarki folder, file, dan symbolic link."""
        target_path = self.current_path if path is None else self._normalize_path(path)
        root_id = self._get_node_id(target_path)

        if root_id is None or not self.graph._is_valid_active_node(root_id):
            raise FileNotFoundError("Path tidak ditemukan")

        lines = [self._get_name(target_path)]
        visited = {root_id}

        def get_children(folder_id):
            result = []
            children_tree = self._get_children_tree(folder_id)
            if children_tree is None:
                return result
            for name in children_tree.inorder():
                child_id = children_tree.search(name)
                if child_id is not None and self.graph._is_valid_active_node(child_id):
                    result.append((name, child_id))
            return result

        def walk(node_id, prefix=""):
            children = get_children(node_id)
            for index, (name, child_id) in enumerate(children):
                is_last = index == len(children) - 1
                connector = "└── " if is_last else "├── "
                child_prefix = prefix + ("    " if is_last else "│   ")
                node_type = self.graph.node_types[child_id]
                line = prefix + connector + name

                if node_type == "symlink":
                    target_id = None
                    for target, edge_type in self.graph.get_neighbors(child_id):
                        if edge_type == "SYMLINK":
                            target_id = target
                            break
                    if self.graph.is_broken_link(child_id):
                        lines.append(line + " -> [broken link]")
                        continue
                    target_path_str = self._get_path_by_id(target_id)
                    lines.append(line + " -> " + str(target_path_str))
                    if not follow_links:
                        continue
                    if target_id in visited:
                        lines.append(
                            child_prefix + "└── [cycle/already visited]"
                        )
                        continue
                    visited.add(target_id)
                    if self._is_folder(target_id):
                        walk(target_id, child_prefix)
                    continue

                lines.append(line)
                if node_type == "folder":
                    if child_id in visited:
                        lines.append(
                            child_prefix + "└── [cycle/already visited]"
                        )
                        continue
                    visited.add(child_id)
                    walk(child_id, child_prefix)

        if self._is_folder(root_id):
            walk(root_id)

        return "\n".join(lines)
    