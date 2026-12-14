class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = ["." * n for _ in range(n)]
        res = []

        def backtrack(row, board):
            if row == n:
                res.append(board.copy())
                return
            
            for col in range(n):
                if self.isValid(board, row, col):
                    board[row] = board[row][:col] + "Q" + board[row][col + 1:]
                    backtrack(row + 1, board)
                    board[row] = board[row][:col] + "." + board[row][col + 1:]
        
        backtrack(0, board)
        return res
    def isValid(self, board, row, col):
        for i in range(row):
            if board[i][col] == 'Q':
                return False
        
        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j] == 'Q':
                return False
            i -= 1
            j -= 1
        
        i, j = row - 1, col + 1
        while i >= 0 and j < len(board[0]):
            if board[i][j] == 'Q':
                return False
            i -= 1
            j += 1
        
        return True
