class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        rows = [[0] * 9 for _ in range(9)]
        cols = [[0] * 9 for _ in range(9)]
        boxes = [[0] * 9 for _ in range(9)]

        
        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == ".":
                    continue
                num = int(val) - 1
                box_index = (i // 3) * 3 + (j // 3)
                
                if rows[i][num] or cols[j][num] or boxes[box_index][num]:
                    return False
                
                rows[i][num] = 1
                cols[j][num] = 1
                boxes[box_index][num] = 1
        return True
 