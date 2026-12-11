class Solution:
    def findPaths(self, m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:
        memo = {}



        def helper(row,col,mov):
            if (row,col,mov) in memo:
                return memo[(row,col,mov)] 
            if row < 0 or row >= m or col < 0 or col >= n:
                return 1 
            if mov == 0 :
                return 0



            steps = [(1,0),(0,1),(-1,0),(0,-1)]
            moves = 0

            for rs,cs in steps:
                moves +=  helper(row +rs,col +cs, mov - 1)

            memo[(row,col,mov)] = moves 
            return moves

        return helper(startRow,startColumn,maxMove) % 1000000007