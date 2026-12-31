
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        nodes = []
        max_cols = 0
        min_cols = 0

        def make_cords(root,col,row):
            if not root:return
            nonlocal max_cols,min_cols
            max_cols = max(col,max_cols)
            min_cols = min(col,min_cols)

            nodes.append((col,row,root.val))
            make_cords(root.left,col -1,row+1)
            make_cords(root.right,col+1 ,row+1)

            
        make_cords(root,0,0)
        nodes.sort()

        size = max_cols - min_cols
        step = abs(min_cols)
        res = [[] for _ in range(size+1)]

        for col,_,val in nodes:
            res[col+ step].append(val)
                    

        return res







