class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # 1) Get dimensions of matrix
        ROWS, COLS = len(matrix), len(matrix[0])

        # 2) Search for row
        top = 0
        bot = ROWS - 1

        while top <= bot:
            # 3) Compute row to search (middle first)
            row = (top + bot) // 2

            # 4) See if target value is too big or too small than curr row
            if target > matrix[row][-1]:
                # shift top pointer down
                top = row + 1
            elif target < matrix[row][0]:
                # shift bot pointer up
                bot = row - 1
            else:
                break

        # If condition invalid (target not in any rows)
        if not ( top <= bot):
            return False

        # 5) Binary search curr row target is in
        row = (top + bot) // 2
        l = 0
        r = COLS - 1
        while l <= r:
            m = (l + r) // 2
            
            # Search to the right
            if target > matrix[row][m]:
                l = m + 1

            # Search to the left
            elif target < matrix[row][m]:
                r = m - 1

            # Target found
            else:
                return True
        return False

            