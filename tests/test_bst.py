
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

