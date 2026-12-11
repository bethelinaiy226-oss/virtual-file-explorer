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
