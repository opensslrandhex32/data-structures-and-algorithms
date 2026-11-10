import sys


class Node:
    __slots__ = ("data", "left", "right")

    def __init__(self, key):
        self.data = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None
        self.count = 0

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            self.count += 1
            return
        cur = self.root
        while True:
            if key < cur.data:
                if cur.left is not None:
                    cur = cur.left
                else:
                    cur.left = Node(key)
                    self.count += 1
                    return
            elif key > cur.data:
                if cur.right is not None:
                    cur = cur.right
                else:
                    cur.right = Node(key)
                    self.count += 1
                    return
            else:
                return

    def size(self):
        return self.count


bst = BinarySearchTree()
for tok in sys.stdin.read().split():
    num = int(tok)
    if num == 0:
        break
    bst.insert(num)

print(bst.size())
