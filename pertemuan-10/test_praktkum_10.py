
class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node

    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False

        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    # Menghitung tinggi pohon
    def get_height(self, node):
        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    # Menghitung Balance Factor
    def get_balance_factor(self, node):
        if node is None:
            return 0

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return left_height - right_height


# Simulasi Right Rotation
def right_rotate(z):
    y = z.left
    T3 = y.right

    y.right = z
    z.left = T3

    return y


# Simulasi Left Rotation
def left_rotate(z):
    y = z.right
    T2 = y.left

    y.left = z
    z.right = T2

    return y


if __name__ == "__main__":

    # BST SEIMBANG
    bst_balanced = BinarySearchTree()

    for data in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(data)

    print("=== BST SEIMBANG ===")
    print("Inorder:", bst_balanced.inorder_traversal())
    print("Tinggi Pohon:", bst_balanced.get_height(bst_balanced.root))
    print("Balance Factor Root:",
          bst_balanced.get_balance_factor(bst_balanced.root))

    # BST TIDAK SEIMBANG
    bst_skewed = BinarySearchTree()

    for data in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(data)

    print("\n=== BST TIDAK SEIMBANG ===")
    print("Inorder:", bst_skewed.inorder_traversal())
    print("Tinggi Pohon:", bst_skewed.get_height(bst_skewed.root))
    print("Balance Factor Root:",
          bst_skewed.get_balance_factor(bst_skewed.root))

    # SIMULASI LEFT ROTATION
    print("\n=== SIMULASI LEFT ROTATION ===")

    tinggi_sebelum = bst_skewed.get_height(bst_skewed.root)

    # Melakukan beberapa rotasi kiri
    rotated_root = left_rotate(bst_skewed.root)
    rotated_root.right = left_rotate(rotated_root.right)
    rotated_root.right.right = left_rotate(rotated_root.right.right)
    rotated_root = left_rotate(rotated_root)

    # Memperbarui root BST
    bst_skewed.root = rotated_root

    print("Root Setelah Rotasi:", bst_skewed.root.key)
    print("Tinggi Sebelum Rotasi:", tinggi_sebelum)
    print("Tinggi Setelah Rotasi:",
          bst_skewed.get_height(bst_skewed.root))
    print("Balance Factor Root Setelah Rotasi:",
          bst_skewed.get_balance_factor(bst_skewed.root))
    print("Inorder Setelah Rotasi:",
          bst_skewed.inorder_traversal())
