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

    def order_up_not_leaves(self):
        return self._order_up_not_leaves(self.root)

    def _order_up_not_leaves(self, node):
        if node is None:
            return []
        if node.right is not None and node.left is not None:
            return self._order_up_not_leaves(node.left) + [node.data] + self._order_up_not_leaves(node.right)
        return self._order_up_not_leaves(node.left) + self._order_up_not_leaves(node.right)

input_data = input().split()
bst = BinarySearchTree()

for num_str in input_data[:-1]:
    bst.insert(int(num_str))

leaves = bst.order_up_not_leaves()
for x in leaves:
    print(x)
