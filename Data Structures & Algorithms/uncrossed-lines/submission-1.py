class Solution:
    def maxUncrossedLines(self, nums1: List[int], nums2: List[int]) -> int:
        dp = {}

        def helper(i,j):
            if  i >= len(nums1) or j >= len(nums2):
                return 0

            if (i,j) in dp :
                return dp[(i,j)]

            connetions= 0
 
            # connect i , j
            if nums1[i] == nums2[j]:
                connetions = 1 + helper(i + 1, j + 1)
            else:
                connetions = max(
                    helper(i +1,j),
                    helper(i,j + 1),
            )

            dp[(i,j)] = connetions
            return connetions


        return helper(0,0)


            
