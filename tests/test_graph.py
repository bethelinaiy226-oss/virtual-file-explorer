from structures.graph import DirectedGraph


def test_add_node():
    print("=== TEST ADD NODE ===")

    graph = DirectedGraph()

    root = graph.add_node("root", "folder")
    folder = graph.add_node("a", "folder")
    file = graph.add_node("f", "file")
    link = graph.add_node("loop", "symlink")

    print("Root ID:", root)
    print("Folder ID:", folder)
    print("File ID:", file)
    print("Symlink ID:", link)

    assert root == 0
    assert folder == 1
    assert file == 2
    assert link == 3
    assert len(graph.adjacency_list) == 4

    print("Add node berhasil.")


def test_add_edge_and_neighbors():
    print("\n=== TEST ADD EDGE ===")

    graph = DirectedGraph()

    root = graph.add_node("root", "folder")
    folder = graph.add_node("a", "folder")
    file = graph.add_node("f", "file")
    link = graph.add_node("loop", "symlink")

    assert graph.add_edge(root, folder, "CONTAINMENT") is True
    assert graph.add_edge(root, file, "CONTAINMENT") is True
    assert graph.add_edge(folder, link, "CONTAINMENT") is True
    assert graph.add_edge(link, folder, "SYMLINK") is True

    print("Neighbors root:", graph.get_neighbors(root))
    print("Neighbors folder:", graph.get_neighbors(folder))
    print("Neighbors symlink:", graph.get_neighbors(link))

    assert graph.get_neighbors(root) == [
        (folder, "CONTAINMENT"),
        (file, "CONTAINMENT"),
    ]

    assert graph.get_neighbors(folder) == [
        (link, "CONTAINMENT"),
    ]

    assert graph.get_neighbors(link) == [
        (folder, "SYMLINK"),
    ]

    print("Add edge dan neighbors berhasil.")


def test_invalid_edges():
    print("\n=== TEST INVALID EDGE ===")

    graph = DirectedGraph()

    root = graph.add_node("root", "folder")
    file = graph.add_node("file.txt", "file")
    link = graph.add_node("link", "symlink")

    assert graph.add_edge(file, root, "CONTAINMENT") is False
    assert graph.add_edge(root, file, "SYMLINK") is False

    try:
        graph.add_edge(root, file, "UNKNOWN")
        assert False
    except ValueError:
        pass

    assert graph.add_edge(root, file, "CONTAINMENT") is True
    assert graph.add_edge(root, file, "CONTAINMENT") is False
    assert graph.add_edge(99, file, "CONTAINMENT") is False

    print("Invalid edge berhasil ditangani.")


def test_traverse_without_cycle():
    print("\n=== TEST TRAVERSE TANPA CYCLE ===")

    graph = DirectedGraph()

    root = graph.add_node("root", "folder")
    folder = graph.add_node("a", "folder")
    file = graph.add_node("f", "file")
    link = graph.add_node("loop", "symlink")

    graph.add_edge(root, folder, "CONTAINMENT")
    graph.add_edge(root, file, "CONTAINMENT")
    graph.add_edge(folder, link, "CONTAINMENT")
    graph.add_edge(link, folder, "SYMLINK")

    result = graph.traverse(root)

    print("Hasil traversal:", result)

    assert result == [root, folder, link, file]

    print("Traversal tanpa follow_links berhasil.")


def test_traverse_with_cycle():
    print("\n=== TEST TRAVERSE DENGAN CYCLE ===")

    graph = DirectedGraph()

    root = graph.add_node("root", "folder")
    folder = graph.add_node("a", "folder")
    file = graph.add_node("f", "file")
    link = graph.add_node("loop", "symlink")

    graph.add_edge(root, folder, "CONTAINMENT")
    graph.add_edge(root, file, "CONTAINMENT")
    graph.add_edge(folder, link, "CONTAINMENT")
    graph.add_edge(link, folder, "SYMLINK")

    result = graph.traverse(root, follow_links=True)

    print("Hasil traversal:", result)

    assert result == [root, folder, link, file]
    assert len(result) == len(set(result))

    print("Cycle berhasil ditangani.")


def test_remove_node():
    print("\n=== TEST REMOVE NODE ===")

    graph = DirectedGraph()

    root = graph.add_node("root", "folder")
    folder = graph.add_node("a", "folder")
    file = graph.add_node("f", "file")

    graph.add_edge(root, folder, "CONTAINMENT")
    graph.add_edge(root, file, "CONTAINMENT")

    print("Delete folder:", graph.remove_node(folder))

    assert graph.remove_node(folder) is False
    assert graph.active[folder] is False
    assert graph.get_neighbors(root) == [
        (file, "CONTAINMENT"),
    ]

    print("Node berhasil dinonaktifkan.")


def test_broken_symlink():
    print("\n=== TEST BROKEN SYMLINK ===")

    graph = DirectedGraph()

    root = graph.add_node("root", "folder")
    folder = graph.add_node("a", "folder")
    link = graph.add_node("loop", "symlink")

    graph.add_edge(root, folder, "CONTAINMENT")
    graph.add_edge(root, link, "CONTAINMENT")
    graph.add_edge(link, folder, "SYMLINK")

    print("Sebelum target dihapus:")
    assert graph.is_broken_link(link) is False

    print("Hapus target:", graph.remove_node(folder))

    print("Apakah link broken?", graph.is_broken_link(link))
    assert graph.is_broken_link(link) is True

    result = graph.traverse(root, follow_links=True)
    print("Hasil traversal:", result)
    print("Broken links:", graph.broken_links)

    assert result == [root, link]
    assert graph.broken_links == [(link, folder)]

    print("Broken symlink berhasil dikenali.")


def test_empty_graph():
    print("\n=== TEST EMPTY GRAPH ===")

    graph = DirectedGraph()

    assert graph.get_neighbors(0) == []
    assert graph.traverse(0) == []
    assert graph.remove_node(0) is False
    assert graph.is_broken_link(0) is False

    print("Empty graph berhasil ditangani.")


if __name__ == "__main__":
    test_add_node()
    test_add_edge_and_neighbors()
    test_invalid_edges()
    test_traverse_without_cycle()
    test_traverse_with_cycle()
    test_remove_node()
    test_broken_symlink()
    test_empty_graph()

    print("\n=== SEMUA TEST GRAPH BERHASIL ===")
    