# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def is_within_range(node, low, high):
            if node is None:
                return True
            if node.val <= low or node.val >= high:
                return False
            left = is_within_range(node.left, low, node.val)
            right = is_within_range(node.right, node.val, high)
            return right and left
        return is_within_range(root, float("-inf"), float("inf"))
        