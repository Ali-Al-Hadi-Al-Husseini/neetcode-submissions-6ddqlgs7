class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        
        
        def get_max_square(row,col):
            curr_square = 1

            row_end = row
            while row_end +1 < len(matrix) and matrix[row_end+1][col] == "1" :
                row_end += 1 

            col_end = col
            while col_end+ 1 < len(matrix[0]) and matrix[row][col_end+1] == "1" :
                col_end += 1 

            diff = min(row_end - row, col_end-col)
            for r in range(row+1, min(row+diff+1, len(matrix))):
                for c in range(col+1, min(col+diff+1,len(matrix[0]))):
                    if matrix[r][c] != "1":
                        return curr_square
                    
                    if r- row == c - col:
                        curr_square += 1
            return curr_square


        max_square = 0
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                if matrix[row][col] == "0":
                    continue
                max_square = max(max_square,get_max_square(row,col))

        return max_square ** 2  if max_square > 1 else max_square


[
["1","1","1"],
["1","0","1"],
["1","1","1"]]
