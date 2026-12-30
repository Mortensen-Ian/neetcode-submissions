class Solution:
    def preProcess(self, board, d):
        for i in range(len(board[0])):
            if board[0][i] == "O":
                board[0][i] = "E"
                d.append((0,i))
            if board[len(board)-1][i] == "O":
                board[len(board)-1][i] = "E"
                d.append((len(board)-1,i))
        for j in range(1,len(board)-1):
            if board[j][0] == "O":
                board[j][0] = "E"
                d.append((j,0))
            if board[j][len(board[0])-1] == "O":
                board[j][len(board[0])-1] = "E"
                d.append((j,len(board[0])-1))

    def solve(self, board: List[List[str]]) -> None:
        d = deque()
        self.preProcess(board,d)
        
        ## BFS
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        while d:
            for _ in range(len(d)):
                r,c = d.popleft()
                for x,y in dirs:
                    newX = x+r
                    newY = y+c
                    if (newX >= 0 and newX < len(board) and
                        newY >= 0 and newY < len(board[0]) and
                        board[newX][newY] == "O"):
                        board[newX][newY] = "E"
                        d.append((newX,newY))
        
        # Find unfound surrounded regions
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == "E":
                    board[r][c] = "O"
                elif board[r][c] == "O":
                    board[r][c] = "X"
    
                