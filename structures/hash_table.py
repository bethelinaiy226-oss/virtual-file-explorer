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
    node = self.buckets[self._index(key)]
    while node is not None:
      if node.key == key:
        return node
      node = node.next
    return None
