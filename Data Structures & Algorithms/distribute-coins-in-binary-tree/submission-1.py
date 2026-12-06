# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        self.res = 0

        def dfs(curr):
            if not curr :
                return 0

            reml = dfs(curr.left)
            remr = dfs(curr.right)

            remaining = curr.val -1 + reml + remr

            self.res += abs(remaining)
            return remaining

        dfs(root)
        return self.res