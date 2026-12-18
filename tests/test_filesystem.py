from filesystem.explorer import FileSystem


def assert_consistent(fs):
    problems = fs.check_consistency()
    assert problems == [], problems


def expect_error(error_type, func, *args):
    try:
        func(*args)
    except error_type:
        return
    raise AssertionError("seharusnya raise " + error_type.__name__)


def sample_fs(order=3):
    fs = FileSystem(btree_order=order)
    fs.mkdir("docs")
    fs.mkdir("pics")
    fs.cd("docs")
    fs.touch("b.txt", 200)
    fs.touch("a.txt", 100)
    fs.cd("/pics")
    fs.touch("cat.jpg", 2000)
    fs.cd("/")
    return fs


# Touch/mkdir
def test_touch():
    fs = FileSystem()
    fs.touch("a.txt", 50)
    node = fs.path_table.get("/a.txt")
    assert node is not None and node.size == 50
    assert fs.root.children.search("a.txt") is node
    assert fs.size_index.contains(50, node.id)
    assert (node.id, "CONTAINMENT") in fs.graph.get_neighbors(fs.root.id)
    assert_consistent(fs)


def test_mkdir():
    fs = FileSystem()
    fs.mkdir("docs")
    node = fs.path_table.get("/docs")
    assert node.kind == "folder" and node.children is not None
    assert fs.root.children.search("docs") is node
    assert_consistent(fs)


def test_ls_sort():
    fs = FileSystem()
    for name in ["zeta", "alpha", "mid"]:
        fs.touch(name, 1)
    fs.mkdir("beta")
    assert fs.ls() == ["alpha (1)", "beta/", "mid (1)", "zeta (1)"]


def test_duplicate_name():
    fs = sample_fs()
    before = (len(fs.path_table), len(fs.size_index), len(fs.root.children))
    expect_error(FileExistsError, fs.mkdir, "docs")
    expect_error(FileExistsError, fs.touch, "docs", 5)
    expect_error(FileExistsError, fs.ln, "/docs", "pics")
    after = (len(fs.path_table), len(fs.size_index), len(fs.root.children))
    assert before == after
    assert_consistent(fs)


def test_invalid_input():
    fs = FileSystem()
    expect_error(ValueError, fs.mkdir, "a/b")
    expect_error(ValueError, fs.mkdir, "..")
    expect_error(ValueError, fs.touch, "x", -1)
    expect_error(ValueError, fs.touch, "x", "5")
    assert_consistent(fs)


# cd/path/stat
def test_cd_path():
    fs = sample_fs()
    fs.cd("docs")
    assert fs.current_path == "/docs"
    fs.cd("..")
    assert fs.current_path == "/"
    fs.cd("pics/../docs/.")
    assert fs.current_path == "/docs"
    fs.cd("/")
    fs.cd("..")
    assert fs.current_path == "/"
    expect_error(FileNotFoundError, fs.cd, "nope")
    expect_error(NotADirectoryError, fs.cd, "/docs/a.txt")


def test_stat():
    fs = sample_fs()
    lines = fs.stat("/docs/a.txt")
    assert "Size : 100" in lines and "Tipe : file" in lines
    assert "Isi  : 2 item" in fs.stat("docs")
    expect_error(FileNotFoundError, fs.stat, "/docs/zzz")


# find
def test_find_range():
    fs = sample_fs()
    lines, visited = fs.find_by_size(100, 200)
    assert lines == ["/docs/a.txt (100)", "/docs/b.txt (200)"]
    assert visited >= 1
    assert fs.find_by_size(2000, 2000)[0] == ["/pics/cat.jpg (2000)"]
    assert fs.find_by_size(5000, 9000)[0] == []


def test_find_invalid():
    fs = sample_fs()
    expect_error(ValueError, fs.find_by_size, 10, 5)
    expect_error(ValueError, fs.find_by_size, "a", 5)


def test_find_btree_orders():
    results = []
    for order in [3, 16, 128]:
        fs = FileSystem(btree_order=order)
        assert fs.size_index.order == order
        for i in range(200):
            fs.touch("f%03d" % i, (i * 37) % 500)
        results.append(fs.find_by_size(100, 300)[0])
    assert results[0] == results[1] == results[2]
    assert len(results[0]) > 0


# rm
def test_rm_file():
    fs = sample_fs()
    fs.cd("docs")
    node = fs.path_table.get("/docs/a.txt")
    fs.rm("a.txt")
    assert fs.path_table.get("/docs/a.txt") is None
    assert fs.ls() == ["b.txt (200)"]
    assert not fs.size_index.contains(100, node.id)
    assert fs.find_by_size(0, 150)[0] == []
    assert not fs.graph._is_valid_active_node(node.id)
    expect_error(FileNotFoundError, fs.stat, "/docs/a.txt")
    assert_consistent(fs)


def test_rm_folder():
    fs = sample_fs()
    expect_error(ValueError, fs.rm, "docs")
    assert fs.path_table.contains("/docs/a.txt")
    expect_error(ValueError, fs.rm, "/")
    fs.mkdir("kosong")
    fs.rm("kosong")
    assert not fs.path_table.contains("/kosong")
    assert_consistent(fs)


def test_rm_parent():
    fs = sample_fs()
    fs.cd("docs")
    expect_error(ValueError, fs.rm, "..")
    assert fs.current_path == "/docs"


def test_rm_cwd():
    fs = FileSystem()
    fs.mkdir("tmp")
    fs.cd("tmp")
    fs.rm(".")
    assert fs.current_path == "/"
    assert_consistent(fs)


def test_rm_recreate():
    fs = sample_fs()
    fs.cd("docs")
    fs.rm("a.txt")
    fs.touch("a.txt", 999)
    assert fs.find_by_size(100, 100)[0] == []
    assert fs.find_by_size(999, 999)[0] == ["/docs/a.txt (999)"]
    assert_consistent(fs)


# symlink
def test_ln_create():
    fs = sample_fs()
    fs.ln("/docs/a.txt", "shortcut")
    assert fs.ls() == ["docs/", "pics/", "shortcut -> /docs/a.txt"]
    assert "Target: /docs/a.txt (ok)" in fs.stat("shortcut")
    assert_consistent(fs)


def test_ln_invalid_target():
    fs = sample_fs()
    expect_error(FileNotFoundError, fs.ln, "/nope", "x")
    assert_consistent(fs)


def test_ln_broken():
    fs = sample_fs()
    fs.ln("/docs/a.txt", "shortcut")
    fs.cd("docs")
    fs.rm("a.txt")
    fs.cd("/")
    assert fs.ls()[2] == "shortcut -> /docs/a.txt [broken]"
    assert "Target: /docs/a.txt (broken)" in fs.stat("shortcut")
    assert_consistent(fs)
    fs.rm("shortcut")
    assert fs.ls() == ["docs/", "pics/"]
    assert_consistent(fs)


def test_rm_link():
    fs = sample_fs()
    fs.ln("/docs/a.txt", "shortcut")
    fs.rm("shortcut")
    assert fs.path_table.contains("/docs/a.txt")
    assert fs.find_by_size(100, 100)[0] == ["/docs/a.txt (100)"]
    assert_consistent(fs)


def test_cd_link():
    fs = sample_fs()
    fs.ln("/pics", "p")
    fs.cd("p")
    assert fs.current_path == "/pics"
    fs.cd("/")
    fs.cd("pics")
    fs.rm("cat.jpg")
    fs.cd("/")
    fs.rm("pics")
    expect_error(FileNotFoundError, fs.cd, "p")
    assert_consistent(fs)


# tree & cycle
def test_tree_no_follow():
    fs = sample_fs()
    fs.ln("/pics", "p")
    text = fs.tree()
    assert "p -> /pics" in text
    assert text.count("cat.jpg") == 1


def test_tree_cycle():
    fs = sample_fs()
    fs.cd("docs")
    fs.ln("/", "up")
    fs.cd("/")
    text = fs.tree(follow_links=True)
    assert "up -> / [cycle]" in text
    assert len(text.split("\n")) < 40
    assert_consistent(fs)


def test_tree_shared_link():
    fs = FileSystem()
    fs.mkdir("a")
    fs.cd("a")
    fs.touch("f", 1)
    fs.cd("/")
    fs.mkdir("b")
    fs.mkdir("c")
    fs.cd("b")
    fs.ln("/a", "l1")
    fs.cd("/c")
    fs.ln("/a", "l2")
    fs.cd("/")
    text = fs.tree(follow_links=True)
    assert "[cycle]" not in text
    assert text.count("f (1)") == 3


def test_tree_mutual_cycle():
    fs = FileSystem()
    fs.mkdir("a")
    fs.mkdir("b")
    fs.cd("a")
    fs.ln("/b", "to_b")
    fs.cd("/b")
    fs.ln("/a", "to_a")
    fs.cd("/")
    text = fs.tree(follow_links=True)
    assert "[cycle]" in text
    assert len(text.split("\n")) < 30


def test_graph_cycle():
    fs = FileSystem()
    fs.mkdir("a")
    fs.cd("a")
    fs.ln("/a", "me")
    order = fs.graph.traverse(fs.root.id, follow_links=True)
    assert len(order) == 3


def test_hash_resize():
    fs = FileSystem(btree_order=5)
    for i in range(300):
        fs.touch("f%03d" % i, i % 50)
    assert fs.path_table.capacity > 8
    assert fs.path_table.load_factor <= 0.75
    assert_consistent(fs)
    for i in range(0, 300, 3):
        fs.rm("f%03d" % i)
    assert_consistent(fs)
    assert len(fs.find_by_size(0, 49)[0]) == 200
    assert len(fs.ls()) == 200


def test_many_files():
    fs = FileSystem()
    for i in range(1500):
        fs.touch("file%05d" % i, i)
    assert fs.root.children.height() == 1499
    assert len(fs.ls()) == 1500
    assert len(fs.tree().split("\n")) == 1501
    assert len(fs.find_by_size(100, 199)[0]) == 100
    assert_consistent(fs)


def test_consistency_corruption():
    fs = sample_fs()
    fs.path_table.delete("/docs/a.txt")
    assert fs.check_consistency() != []


def test_no_builtin_structures():
    import re
    files = ["filesystem/explorer.py", "node.py", "structures/bst.py", "structures/btree.py",
             "structures/graph.py", "structures/hash_table.py"]
    for name in files:
        with open(name, encoding="utf-8") as handle:
            code = handle.read()
        assert re.search(r"=\s*\{\s*\}|\bdict\(|\bset\(|\{[^}]*:[^}]*\}", code) is None, name
