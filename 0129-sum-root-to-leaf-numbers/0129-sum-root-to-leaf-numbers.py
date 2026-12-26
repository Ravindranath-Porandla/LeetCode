# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        def solve(root, path_sum):
            if root == None:
                return 0
            path_sum = path_sum*10 + root.val
            if not root.left and not root.right:
                return path_sum
            
            return solve(root.left, path_sum) + solve(root.right, path_sum)
        
        return solve(root, 0)