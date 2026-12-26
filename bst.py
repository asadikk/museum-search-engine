class BSTNode[K, V]:
    def __init__(self, key: K, value: V) -> None:
        self.key = key
        self.value = value
        self.left: BSTNode | None = None
        self.right: BSTNode | None = None


class BinarySearchTree[K, V]:

    def __init__(self) -> None:
        self.root: BSTNode | None = None

    def insert(self, key: K, value: V) -> None:
        new_node: BSTNode | None = BSTNode(key, value)

        if self.root is None:
            self.root = new_node
            return

        current: BSTNode = self.root

        while True:
            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    return

                current = current.left

            elif key > current.key:
                if current.right is None:
                    current.right = new_node
                    return

                current = current.right

            else:
                current.value = value

    def contains(self, key: str) -> bool:
        result = self.find(key)

        if result is None:
            return False
        else:
            return True
        
    def find(self, key: str) -> V | None:
        current: BSTNode = self.root

        while current is not None:
            if key == current.key:
                return current.value
            elif key < current.key:
                current = current.left
            else:
                current = current.right

        return None

    def find_range(self, low: str, high: str) -> list[V]:
        array: list[V] = []
        self._range_helper(self.root, low, high, array)
        return array

    def _range_helper(self, node: BSTNode | None, low: str, high: str, array: list[V]) -> None:
        if node is None:
            return

        if low < node.key:
            self._range_helper(node.left, low, high, array)

        if low <= node.key < high:
            array.append(node.value)

        if node.key < high:
            self._range_helper(node.right, low, high, array)

    def remove(self, key: K) -> None:
        current: BSTNode = self.root
        parent_node: BSTNode | None = None

        while current is not None:
            if current.key == key:
                target_node: BSTNode = current
                break

            parent_node = current
            if current.key < key:
                current = current.right
            else:
                current = current.left

        if current is None:
            return

        # 0 children case:
        if target_node.left is None and target_node.right is None:
            if parent_node is None:
                self.root = None
            elif parent_node.left is target_node:
                parent_node.left = None
            else:
                parent_node.right = None

            return

        # 1 child case:
        if target_node.left is None or target_node.right is None:
            if parent_node is None:
                self.root = None
            elif parent_node.left is target_node:
                parent_node.left = None
            else:
                parent_node.right = None

            return
            

        # 2 children case:
        else:
            successor: BSTNode = target_node.right
            successor_parent: BSTNode = target_node

            while successor.left is not None:
                successor_parent = successor
                successor = successor.left

            target_node.key = successor.key

            if successor is target_node.right:
                successor_parent.right = successor.right
            else:
                successor_parent.left = successor.right

            return
