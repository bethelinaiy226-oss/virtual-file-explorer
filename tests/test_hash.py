from hash_table import HashTable

def find_colliding_pair(ht):
    base = "/file0"
    target = ht._index(base)
    i = 1
    while True:
        other = "/file" + str(i)
        if ht._index(other) == target:
            return base, other
        i += 1

def test_insert_apple():
    ht = HashTable()
    ht.put("apple", 10)
    assert len(ht) == 1
    assert ht.contains("apple") is True

def test_get_apple():
    ht = HashTable()
    ht.put("apple", 10)
    assert ht.get("apple") == 10

def test_get_unknown():
    ht = HashTable()
    ht.put("apple", 10)
    assert ht.get("unknown") is None
    assert ht.get("unknown", "kosong") == "kosong"
    assert ht.contains("unknown") is False

def test_update_does_not_grow():
    ht = HashTable()
    ht.put("a", 1)
    ht.put("a", 2)
    assert ht.get("a") == 2
    assert len(ht) == 1

def test_collision():
    ht = HashTable()
    k1, k2 = find_colliding_pair(ht)
    ht.put(k1, "satu")
    ht.put(k2, "dua")
    assert ht._index(k1) == ht._index(k2)
    assert ht.max_chain_length() == 2
    assert ht.get(k1) == "satu"
    assert ht.get(k2) == "dua"
    assert ht.delete(k1) is True
    assert ht.get(k1) is None
    assert ht.get(k2) == "dua"

def test_delete_apple():
    ht = HashTable()
    ht.put("apple", 10)
    assert ht.delete("apple") is True
    assert ht.get("apple") is None
    assert ht.contains("apple") is False
    assert len(ht) == 0
    assert ht.delete("apple") is False

def test_delete_middle_of_chain():
    ht = HashTable()
    ht._capacity = 1
    ht._buckets = [None]
    ht._size = 0
    ht.MAX_LOAD_FACTOR = 100
    for k in ["x", "y", "z"]:
        ht.put(k, k)
    assert ht.max_chain_length() == 3
    assert ht.delete("y") is True
    assert ht.get("x") == "x" and ht.get("z") == "z"
    assert len(ht) == 2

def test_resize_triggered():
    ht = HashTable()
    for i in range(6):
        ht.put("k" + str(i), i)
    assert ht.capacity == 8
    ht.put("k6", 6)
    assert ht.capacity == 16
    assert ht.load_factor <= 0.75

def test_get_after_resize():
    ht = HashTable()
    for i in range(1000):
        ht.put("k" + str(i), i)
    assert ht.capacity > 8
    assert len(ht) == 1000
    for i in range(1000):
        assert ht.get("k" + str(i)) == i

def test_delete_after_resize():
    ht = HashTable()
    for i in range(100):
        ht.put("f" + str(i), i)
    for i in range(0, 100, 2):
        assert ht.delete("f" + str(i)) is True
    assert len(ht) == 50
    assert ht.get("f1") == 1
    assert ht.get("f2") is None

if __name__ == "__main__":
    import run_tests
    run_tests.run_module("test_hash")
