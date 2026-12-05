class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def tryExist(i, row, col):
            if i >= len(word):
                return True
            if (row < 0 or col < 0 or 
                row >= len(board) or col >= len(board[0]) or
                board[row][col] != word[i]):
                return False
            board[row][col] = "!"
            res = (tryExist(i+1,row+1, col) or
                    tryExist(i+1, row, col + 1) or
                    tryExist(i+1, row-1, col) or
                    tryExist(i+1, row, col -1))
            board[row][col] = word[i]
            return res
        for row in range(len(board)):
            for col in range(len(board[0])):
                if tryExist(0, row, col):
                    return True
        return False
        
            