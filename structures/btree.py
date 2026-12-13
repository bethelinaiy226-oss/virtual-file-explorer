class _Entry:
  def __init__(self, key):
    self.key = key
    self.deleted = False

class _BTreeNode:
  def __init__(self, leaf):
    self.leaf = leaf
    self.entries = []
    self.children = []

class BTree:
  def __init__(self, order=3):
    if order < 3:
      raise ValueError("order minimal 3")
    self.order = order
    self.max_keys = order - 1
    self.root = _BTreeNode(leaf=True)
    self.last_visited = 0
    self._live_count = 0

  def __len__(self):
    return self._live_count
