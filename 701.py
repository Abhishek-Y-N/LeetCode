# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        newnode=TreeNode(val)
        if root is None:
            return newnode

        temp = root

        while True:
            if val < temp.val:
                if temp.left is None:
                    temp.left = newnode
                    break
                else:
                    temp = temp.left
            else:
                if temp.right is None:
                    temp.right = newnode
                    break
                else:
                    temp = temp.right

        return root