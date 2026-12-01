class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        memo = {(-1,-1):0}

        def helper(row,col):
            if row >= len(matrix) or col >= len(matrix[0]):
                return 0
            if (row,col)in memo:
                return memo[(row,col)]

            diag = helper(row+1,col+1)
            down = helper(row+1,col)
            right = helper(row,col+1)
            memo[(row,col)] = 1 + min(right,down,diag) if matrix[row][col] != "0" else 0 
            return memo[(row,col)]

        helper(0,0)
        print(memo)
        return max(memo.values()) ** 2 