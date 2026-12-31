
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        nodes = []

        def make_cords(root):
            if not root:return
            if root.left:
                root.left.row = root.row + 1
                root.left.col = root.col - 1
                make_cords(root.left)

            if root.right:
                root.right.row = root.row + 1
                root.right.col = root.col + 1 
                make_cords(root.right)
            nodes.append(root)
            



        root.row = 0
        root.col = 0
        make_cords(root)
        nodes.sort(key=lambda x: x.col)


        res = []
        i = 0

        while i < len(nodes):
            min_heap = []
            curr_node = nodes[i]

            if i < len(nodes) -1  and nodes[i + 1].col == curr_node.col :
                next_node = nodes[i + 1]
                while i < len(nodes) -1 and curr_node.col == next_node.col:
                    heapq.heappush(min_heap, (curr_node.row, curr_node.val))
                    i += 1 

                    curr_node = nodes[i]
                    if i < len(nodes) -1:
                        next_node = nodes[i+1]
            heapq.heappush(min_heap, (curr_node.row, curr_node.val))
            i  += 1 


            res.append(min_heap)


            

        for i,min_heap in enumerate(res):
            curr_res = []
            while min_heap:
                _,val = heapq.heappop(min_heap)
                curr_res.append(val)

            res[i] = curr_res

        return res







