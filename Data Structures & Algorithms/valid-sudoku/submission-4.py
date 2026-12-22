class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #hashmap for rows, cols, and cols
        cols = defaultdict(set)
        rows = defaultdict(set)
        squares = defaultdict(set) # key: row / 3, col / 3

        #iterate over grid
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".": #skip empty space
                    continue
                if (board[i][j] in rows[i] or 
                    board[i][j] in cols[j] or
                    board[i][j] in squares[(i // 3, j // 3)] ): #repeating row value
                    return False
                
                #make sure to add curr board values in hashmap
                cols[j].add(board[i][j])
                rows[i].add(board[i][j])
                squares[(i // 3, j // 3)].add(board[i][j])

        return True