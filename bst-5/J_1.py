import sys


class Node:
    __slots__ = ("data", "count", "left", "right")

    def __init__(self, key):
        self.data = key
        self.count = 1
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
                cur.count += 1
                return

    def order_up(self):
        # итеративный in-order обход: без рекурсии и без склейки списков
        res = []
        stack = []
        cur = self.root
        while stack or cur is not None:
            while cur is not None:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            res.append(f"{cur.data} {cur.count}")
            cur = cur.right
        return res


bst = BinarySearchTree()
for tok in sys.stdin.read().split():
    num = int(tok)
    if num == 0:
        break
    bst.insert(num)

out = bst.order_up()
if out:
    sys.stdout.write("\n".join(out) + "\n")
