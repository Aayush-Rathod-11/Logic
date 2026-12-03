# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0

        def depth(node: Optional[TreeNode]) -> int:
            nonlocal best
            if not node:
                return 0

            left = depth(node.left)
            right = depth(node.right)

            # Longest path through `node` connects its deepest left and right branches
            path_len = left + right
            if path_len > best:
                best = path_len

            return 1 + (left if left > right else right)

        depth(root)
        return best