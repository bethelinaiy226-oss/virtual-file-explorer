
from structures.bst import BST


def test_insert_and_search():
    bst = BST()

    print("=== TEST INSERT ===")
    assert bst.insert("docs", "Folder docs") is True
    assert bst.insert("src", "Folder src") is True
    assert bst.insert("app", "Folder app") is True
    assert bst.insert("tmp", "Folder tmp") is True
    assert bst.insert("bin", "Folder bin") is True

    print("Semua data berhasil dimasukkan.")

    print("\n=== TEST DUPLICATE ===")
    print("Insert duplicate:", bst.insert("docs", "Folder docs"))
    assert bst.insert("docs", "Folder docs") is False

    print("\n=== TEST SEARCH ===")
    print("Search app:", bst.search("app"))
    print("Search xyz:", bst.search("xyz"))
    assert bst.search("app") == "Folder app"
    assert bst.search("xyz") is None

    print("\n=== TEST INORDER ===")
    empty_bst = BST()
    print("Inorder BST kosong:", empty_bst.inorder())
    print("Inorder BST:", bst.inorder())
    assert empty_bst.inorder() == []
    assert bst.inorder() == ["app", "bin", "docs", "src", "tmp"]


def test_delete():
    print("\n=== TEST DELETE ===")

    bst1 = BST()
    bst1.insert(10, "A")
    bst1.insert(5, "B")
    bst1.insert(15, "C")
    print("Hapus leaf 5:", bst1.delete(5))
    print("Hasil:", bst1.inorder())
    assert bst1.inorder() == [10, 15]

    bst2 = BST()
    bst2.insert(10, "A")
    bst2.insert(5, "B")
    bst2.insert(3, "C")
    print("Hapus node 5:", bst2.delete(5))
    print("Hasil:", bst2.inorder())
    assert bst2.inorder() == [3, 10]

    bst3 = BST()
    bst3.insert(10, "A")
    bst3.insert(5, "B")
    bst3.insert(20, "C")
    bst3.insert(15, "D")
    bst3.insert(25, "E")
    print("Hapus node 10:", bst3.delete(10))
    print("Hasil:", bst3.inorder())
    assert bst3.inorder() == [5, 15, 20, 25]

    bst4 = BST()
    bst4.insert(10, "A")
    print("Hapus root 10:", bst4.delete(10))
    print("Hasil:", bst4.inorder())
    print("Hapus key 99:", bst4.delete(99))
    assert bst4.inorder() == []
    assert bst4.delete(99) is False

    print("\n=== PENGUJIAN TAMBAHAN DELETE ===")

    bst5 = BST()
    bst5.insert(10, "A")
    bst5.insert(15, "B")
    print("\n1. Hapus root dengan anak kanan")
    print("Delete 10:", bst5.delete(10))
    print("Inorder:", bst5.inorder())
    print("Root baru:", bst5.root.key if bst5.root else None)
    assert bst5.inorder() == [15]
    assert bst5.root.key == 15

    bst6 = BST()
    bst6.insert(20, "A")
    bst6.insert(10, "B")
    bst6.insert(30, "C")
    bst6.insert(5, "D")
    bst6.insert(15, "E")
    bst6.insert(12, "F")
    bst6.insert(17, "G")
    print("\n2. Hapus node bukan root dengan dua anak")
    print("Delete 10:", bst6.delete(10))
    print("Inorder:", bst6.inorder())
    assert bst6.inorder() == [5, 12, 15, 17, 20, 30]

    bst7 = BST()
    bst7.insert(20, "A")
    bst7.insert(10, "B")
    bst7.insert(30, "C")
    bst7.insert(25, "D")
    bst7.insert(27, "E")
    bst7.insert(35, "F")
    print("\n3. Hapus node dengan successor yang memiliki anak kanan")
    print("Delete 20:", bst7.delete(20))
    print("Inorder:", bst7.inorder())
    assert bst7.inorder() == [10, 25, 27, 30, 35]

    bst8 = BST()
    print("\n4. Hapus dari BST kosong")
    print("Delete 10:", bst8.delete(10))
    print("Inorder:", bst8.inorder())
    assert bst8.delete(10) is False
    assert bst8.inorder() == []


def test_height_and_visited():
    print("\n=== TEST HEIGHT ===")

    empty = BST()
    print("Empty height:", empty.height())
    assert empty.height() == -1

    single = BST()
    single.insert(10, "A")
    print("Single node height:", single.height())
    assert single.height() == 0

    tree = BST()
    tree.insert(10, "A")
    tree.insert(5, "B")
    tree.insert(15, "C")
    tree.insert(3, "D")
    tree.insert(7, "E")
    print("Tree height:", tree.height())
    assert tree.height() == 2

    print("\n=== TEST VISITED ===")

    search_tree = BST()
    search_tree.insert("docs", "Folder docs")
    search_tree.insert("src", "Folder src")
    search_tree.insert("app", "Folder app")
    search_tree.insert("tmp", "Folder tmp")
    search_tree.insert("bin", "Folder bin")

    print("Search app:", search_tree.search("app"))
    print("Visited:", search_tree.visited)
    assert search_tree.visited == 2

    print("Search xyz:", search_tree.search("xyz"))
    print("Visited:", search_tree.visited)
    assert search_tree.visited == 3

    print("Search docs:", search_tree.search("docs"))
    print("Visited:", search_tree.visited)
    assert search_tree.visited == 1

def test_edge_cases():
    print("\n=== LANGKAH 6: TEST INSERT ASCENDING ===")
    ascending = BST()
    for number in [1, 2, 3, 4, 5]:
        ascending.insert(number, str(number))

    print("Inorder:", ascending.inorder())
    print("Height:", ascending.height())
    assert ascending.inorder() == [1, 2, 3, 4, 5]
    assert ascending.height() == 4

    print("\n=== TEST INSERT DESCENDING ===")
    descending = BST()
    for number in [5, 4, 3, 2, 1]:
        descending.insert(number, str(number))

    print("Inorder:", descending.inorder())
    print("Height:", descending.height())
    assert descending.inorder() == [1, 2, 3, 4, 5]
    assert descending.height() == 4

    print("\n=== TEST INSERT CAMPURAN ===")
    mixed = BST()
    for number in [40, 20, 60, 10, 30, 50, 70]:
        mixed.insert(number, str(number))

    print("Inorder:", mixed.inorder())
    print("Height:", mixed.height())
    assert mixed.inorder() == [10, 20, 30, 40, 50, 60, 70]

    print("\n=== TEST DUPLIKAT TIDAK MENGUBAH BST ===")
    duplicate = BST()
    duplicate.insert(20, "A")
    duplicate.insert(10, "B")
    duplicate.insert(30, "C")

    before_inorder = duplicate.inorder()
    before_height = duplicate.height()
    before_root_value = duplicate.root.value

    result = duplicate.insert(20, "Data baru")
    print("Insert duplicate:", result)
    print("Inorder sebelum:", before_inorder)
    print("Inorder sesudah:", duplicate.inorder())
    assert result is False
    assert duplicate.inorder() == before_inorder
    assert duplicate.height() == before_height
    assert duplicate.root.value == before_root_value

    print("\n=== TEST INORDER SETELAH DELETE ===")
    delete_test = BST()
    for number in [40, 20, 60, 10, 30, 50, 70]:
        delete_test.insert(number, str(number))

    delete_test.delete(10)
    delete_test.delete(60)
    print("Inorder setelah delete:", delete_test.inorder())
    assert delete_test.inorder() == [20, 30, 40, 50, 70]

    print("\n=== TEST EDGE CASE BST KOSONG ===")
    empty_test = BST()
    print("Inorder:", empty_test.inorder())
    print("Search:", empty_test.search(10))
    print("Delete:", empty_test.delete(10))
    print("Height:", empty_test.height())
    print("Visited:", empty_test.visited)
    assert empty_test.inorder() == []
    assert empty_test.search(10) is None
    assert empty_test.delete(10) is False
    assert empty_test.height() == -1
    assert empty_test.visited == 0

    print("\n=== TEST KEY TIDAK DITEMUKAN ===")
    missing_test = BST()
    missing_test.insert(20, "A")
    missing_test.insert(10, "B")
    missing_test.insert(30, "C")
    print("Search 99:", missing_test.search(99))
    print("Delete 99:", missing_test.delete(99))
    assert missing_test.search(99) is None
    assert missing_test.delete(99) is False
    assert missing_test.inorder() == [10, 20, 30]

    print("\n=== TEST RESET VISITED ===")
    visited_test = BST()
    for number in [40, 20, 60, 10, 30, 50, 70]:
        visited_test.insert(number, str(number))

    visited_test.search(10)
    print("Visited search 10:", visited_test.visited)
    assert visited_test.visited == 3

    visited_test.search(70)
    print("Visited search 70:", visited_test.visited)
    assert visited_test.visited == 3

    visited_test.search(40)
    print("Visited search 40:", visited_test.visited)
    assert visited_test.visited == 1

    print("\n=== SEMUA TEST LANGKAH 6 BERHASIL ===")


if __name__ == "__main__":
    test_insert_and_search()
    test_delete()
    test_height_and_visited()
    test_edge_cases()
