class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #1) create defaultdict in set format for rows, cols, and squares
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set) #key: row // 3, col // 3

        #2) Iterate over grid
        for i in range(9):
            for j in range(9):

                #4) Skip empty cells in board
                if board[i][j] == ".":
                    continue

                #5) If repeating row value return False
                if (
                    board[i][j] in rows[i] or
                    board[i][j] in cols[j] or
                    board[i][j] in squares[(i // 3, j // 3)]
                ):
                    return False

                #3) Add current board values in hashset
                cols[j].add(board[i][j])
                rows[i].add(board[i][j])
                squares[(i // 3, j // 3)].add(board[i][j])
        
        #6) return True if passed
        return True