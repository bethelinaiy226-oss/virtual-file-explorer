
from structures.bst import BST

bst = BST()

print("=== TEST INSERT ===")
print(bst.insert("docs", "Folder docs"))
print(bst.insert("src", "Folder src"))
print(bst.insert("app", "Folder app"))
print(bst.insert("tmp", "Folder tmp"))
print(bst.insert("bin", "Folder bin"))

print("\n=== TEST DUPLICATE ===")
print(bst.insert("docs", "Folder docs"))

print("\n=== TEST SEARCH ===")
print(bst.search("app"))
print(bst.search("xyz"))


print("\n=== TEST INORDER ===")

empty_bst = BST()
print(empty_bst.inorder())

print(bst.inorder())


print("\n=== TEST DELETE ===")

bst1 = BST()
bst1.insert(10, "A")
bst1.insert(5, "B")
bst1.insert(15, "C")

print("Hapus leaf 5:", bst1.delete(5))
print("Hasil:", bst1.inorder())

bst2 = BST()
bst2.insert(10, "A")
bst2.insert(5, "B")
bst2.insert(3, "C")

print("Hapus node 5:", bst2.delete(5))
print("Hasil:", bst2.inorder())

bst3 = BST()
bst3.insert(10, "A")
bst3.insert(5, "B")
bst3.insert(20, "C")
bst3.insert(15, "D")
bst3.insert(25, "E")

print("Hapus node 10:", bst3.delete(10))
print("Hasil:", bst3.inorder())

bst4 = BST()
bst4.insert(10, "A")

print("Hapus root 10:", bst4.delete(10))
print("Hasil:", bst4.inorder())

print("Hapus key 99:", bst4.delete(99))

print("\n=== PENGUJIAN TAMBAHAN DELETE ===")
bst5 = BST()
bst5.insert(10, "A")
bst5.insert(15, "B")

print("\n1. Hapus root dengan anak kanan")
print("Delete 10:", bst5.delete(10))
print("Inorder:", bst5.inorder())
print("Root baru:", bst5.root.key if bst5.root else None)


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


bst8 = BST()
print("\n4. Hapus dari BST kosong")
print("Delete 10:", bst8.delete(10))
print("Inorder:", bst8.inorder())


print("\n=== TEST HEIGHT ===")

empty = BST()
print("Empty height:", empty.height())

single = BST()
single.insert(10, "A")
print("Single node height:", single.height())

tree = BST()
tree.insert(10, "A")
tree.insert(5, "B")
tree.insert(15, "C")
tree.insert(3, "D")
tree.insert(7, "E")

print("Tree height:", tree.height())


print("\n=== TEST VISITED ===")

search_tree = BST()
search_tree.insert("docs", "Folder docs")
search_tree.insert("src", "Folder src")
search_tree.insert("app", "Folder app")
search_tree.insert("tmp", "Folder tmp")
search_tree.insert("bin", "Folder bin")

print("Search app:", search_tree.search("app"))
print("Visited:", search_tree.visited)

print("Search xyz:", search_tree.search("xyz"))
print("Visited:", search_tree.visited)

print("Search docs:", search_tree.search("docs"))
print("Visited:", search_tree.visited)
