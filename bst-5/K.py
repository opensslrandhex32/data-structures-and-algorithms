class Node:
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
        else:
            cur = self.root
            while True:
                if key < cur.data:
                    if cur.left is None:
                        cur.left = Node(key)
                        break
                    cur = cur.left
                elif key > cur.data:
                    if cur.right is None:
                        cur.right = Node(key)
                        break
                    cur = cur.right
                else:
                    break

    def next_element(self, i):
        cur = self.root
        ans = -1
        while cur:
            if cur.data >= i:
                ans = cur.data
                cur = cur.left
            else:
                cur = cur.right # увелчиваем, если cur.data очень мал
        return ans

n = int(input())
bst = BinarySearchTree()

last_next = False
y = 0

for _ in range(n):
    op, i = input().split()
    i = int(i)
    
    if op == '+':
        if last_next:
            i = (i + y) % 10**9
        bst.insert(i)
        last_next = False
    elif op == '?':
        y = bst.next_element(i)
        print(y)
        last_next = True