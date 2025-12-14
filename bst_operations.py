from typing import Optional


class TreeNode:
    def __init__(self, value: int | float) -> None:
        self.value = value
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


class BST:
    def __init__(self) -> None:
        self.root: Optional[TreeNode] = None

    def insert(self, value: int | float) -> None:
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node: TreeNode, value: int | float) -> None:
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)

    def find_max(self) -> Optional[int | float]:
        if self.root is None:
            return None

        current = self.root
        while current.right is not None:
            current = current.right

        return current.value

    def find_min(self) -> Optional[int | float]:
        if self.root is None:
            return None

        current = self.root
        while current.left is not None:
            current = current.left

        return current.value

    def sum_all_values(self) -> int | float:
        return self._sum_recursive(self.root)

    def _sum_recursive(self, node: Optional[TreeNode]) -> int | float:
        if node is None:
            return 0

        return (
            node.value
            + self._sum_recursive(node.left)
            + self._sum_recursive(node.right)
        )

    def inorder_traversal(self) -> list[int | float]:
        result: list[int | float] = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(
        self, node: Optional[TreeNode], result: list[int | float]
    ) -> None:
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)


if __name__ == "__main__":
    bst = BST()

    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    for val in values:
        bst.insert(val)

    max_value = bst.find_max()  # task 1
    min_value = bst.find_min()  # task 2
    total_sum = bst.sum_all_values()  # task 3

    print(
        f"""
    Tree (in-order): {bst.inorder_traversal()}
    Max value: {max_value}
    Min value: {min_value}
    Sum: {total_sum}
"""
    )
