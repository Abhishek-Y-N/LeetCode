# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        def getRangeSum(root):
            if root is None:
                return 0

            total = 0
            if low <= root.val <= high:
                total = root.val

            if root.val > low:
                total += getRangeSum(root.left)

            if root.val < high:
                total += getRangeSum(root.right)

            return total

        return getRangeSum(root)