# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        result = []
        current_floor = [root]
        while len(current_floor) > 0:
            current_values = []
            next_values = []
            for node in current_floor:
                current_values.append(node.val)
                if node.left is not None:
                    next_values.append(node.left)
                if node.right is not None:
                    next_values.append(node.right)
            result.append(current_values)
            current_floor = next_values
        return result
                

                    
            



        