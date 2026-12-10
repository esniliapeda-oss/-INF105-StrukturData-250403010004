
class BSTNode:
    """Representasi satu simpul pada Binary Search Tree."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST)."""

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

    def get_height(self, node):
        """Menghitung tinggi pohon. Kosong = -1."""
        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def get_balance_factor(self, node):
        """Menghitung Balance Factor = Height(Left) - Height(Right)."""
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )


# --- FUNGSI ROTASI AVL TREE ---

def right_rotate(z):
    """Single Right Rotation untuk kasus Left-Left (LL)."""
    y = z.left
    t3 = y.right

    y.right = z
    z.left = t3

    return y


def left_rotate(z):
    """Single Left Rotation untuk kasus Right-Right (RR)."""
    y = z.right
    t2 = y.left

    y.left = z
    z.right = t2

    return y


# --- PROGRAM UTAMA ---

if __name__ == "__main__":

    # 1. Eksperimen BST Seimbang
    bst_balanced = BinarySearchTree()

    data_balanced = [40, 20, 60, 10, 30, 50, 70]

    for angka in data_balanced:
        bst_balanced.insert(angka)

    print("=== BST SEIMBANG ===")
    print("Inorder:", bst_balanced.inorder_traversal())
    print("Tinggi Pohon:", bst_balanced.get_height(bst_balanced.root))
    print("Balance Factor Root:",
          bst_balanced.get_balance_factor(bst_balanced.root))

    # 2. Eksperimen BST Tidak Seimbang
    bst_skewed = BinarySearchTree()

    data_skewed = [10, 20, 30, 40, 50, 60, 70]

    for angka in data_skewed:
        bst_skewed.insert(angka)

    print("\n=== BST TIDAK SEIMBANG ===")
    print("Inorder:", bst_skewed.inorder_traversal())
    print("Tinggi Pohon:", bst_skewed.get_height(bst_skewed.root))
    print("Balance Factor Root:",
          bst_skewed.get_balance_factor(bst_skewed.root))

    # 3. Simulasi Left Rotation
    print("\n=== SIMULASI LEFT ROTATION ===")

    tinggi_sebelum = bst_skewed.get_height(bst_skewed.root)

    bst_skewed.root = left_rotate(bst_skewed.root)

    tinggi_sesudah = bst_skewed.get_height(bst_skewed.root)

    print("Root Setelah Rotasi:", bst_skewed.root.key)
    print("Tinggi Sebelum Rotasi:", tinggi_sebelum)
    print("Tinggi Setelah Rotasi:", tinggi_sesudah)
    print("Balance Factor Root Setelah Rotasi:",
          bst_skewed.get_balance_factor(bst_skewed.root))
    print("Inorder Setelah Rotasi:", bst_skewed.inorder_traversal())
