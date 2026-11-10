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

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return
        cur = self.root
        while True:
            if key < cur.data:
                if cur.left is None:
                    cur.left = Node(key)
                    return
                cur = cur.left
            elif key > cur.data:
                if cur.right is None:
                    cur.right = Node(key)
                    return
                cur = cur.right
            else:
                return

    def next_element(self, i):
        cur = self.root
        ans = -1
        while cur is not None:
            if cur.data >= i:
                ans = cur.data
                cur = cur.left
            else:
                cur = cur.right
        return ans


MOD = 10 ** 9

data = sys.stdin.buffer.read().split()
n = int(data[0])
bst = BinarySearchTree()
insert = bst.insert
next_element = bst.next_element

out = []
last_next = False
y = 0

pos = 1
for _ in range(n):
    op = data[pos]
    i = int(data[pos + 1])
    pos += 2
    if op == b"+":
        if last_next:
            i = (i + y) % MOD
        insert(i)
        last_next = False
    else:
        y = next_element(i)
        out.append(y)
        last_next = True

if out:
    sys.stdout.write("\n".join(map(str, out)) + "\n")
