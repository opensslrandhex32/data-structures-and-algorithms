class Node:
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
                    cur.count += 1
                    break

    def order_up(self):
        return self._order_up(self.root)

    def _order_up(self, node):
        if node is None:
            return []
        return self._order_up(node.left) + [(node.data, node.count)] + self._order_up(node.right)

input_data = input().split()
bst = BinarySearchTree()

for num_str in input_data[:-1]:
    bst.insert(int(num_str))

elements = bst.order_up()
for el in elements:
    print(*el)