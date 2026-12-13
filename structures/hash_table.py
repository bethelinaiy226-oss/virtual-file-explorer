class _Entry:
  def __init__(self, key, value):
    self.key = key
    self.value = value
    self.next = None

class HashTable:
  INITIAL_CAPACITY = 8
  MAX_LOAD_FACTOR = 0.75

  def __init__(self, capacity=INITIAL_CAPACITY):
    self._capacity = capacity
    self._buckets = [None] * capacity
    self._size = 0

  # Properti
  def __len__(self):
    return self._size

  @property
  def capacity(self):
    return self._capacity

  @property
  def load_factor(self):
    return self._size / self._capacity

  # Hash function
  def _hash(self, key):
    h = 5381
    for ch in key:
      h = (h * 33 + ord(ch)) % (2 ** 32)
    return h

  def _index(self, key):
    return self._hash(key) % self._capacity

  def _find(self, key):
    node = self._buckets[self._index(key)]
    while node is not None:
      if node.key == key:
        return node
      node = node.next
    return None

  # Operasi utama
  def put(self, key, value):
    entry = self._find(key)
    if entry is not None:
        entry.value = value
        return

    idx = self._index(key)
    new_entry = _Entry(key, value)
    new_entry.next = self._buckets[idx]
    self._buckets[idx] = new_entry
    self._size += 1

    if self.load_factor > self.MAX_LOAD_FACTOR:
        self._resize()

  def get(self, key, default=None):
    entry = self._find(key)
    return default if entry is None else entry.value

  def contains(self, key):
    return self._find(key) is not None

  def delete(self, key):
    idx = self._index(key)
    prev = None
    node = self._buckets[idx]
    while node is not None:
      if node.key == key:
        if prev is None:
          self._buckets[idx] = node.next
        else:
          prev.next = node.next
        self._size -= 1
        return True
      prev = node
      node = node.next
    return False

  # Resize
  def _resize(self):
    old_buckets = self._buckets
    self._capacity *= 2
    self._buckets = [None] * self._capacity
    for head in old_buckets:
      node = head
      while node is not None:
        nxt = node.next
        idx = self._index(node.key)
        node.next = self._buckets[idx]
        self._buckets[idx] = node
        node = nxt

  def keys(self):
    result = []
    for head in self._buckets:
      node = head
      while node is not None:
        result.append(node.key)
        node = node.next
    return result

  def max_chain_length(self):
    longest = 0
    for head in self._buckets:
      length = 0
      node = head
      while node is not None:
        length += 1
        node = node.next
      longest = max(longest, length)
    return longest
