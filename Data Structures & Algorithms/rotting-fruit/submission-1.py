class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        d = deque()
        fCount = 0
        visited = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    fCount += 1
                elif grid[r][c] == 2:
                    d.append((r,c))
                    fCount +=1
                    visited.add((r,c))
        t = -1
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]  
        while d:
            fCount -= len(d)
            t+=1
            for _ in range(len(d)):
                row, col = d.popleft()
                grid[row][col] = 2
                for x, y in dirs:
                    newR = x+row
                    newC = y+col
                    if (newR >= 0 and newR < len(grid) and
                        newC >= 0 and newC < len(grid[0]) and
                        grid[newR][newC] == 1 and
                        (newR,newC) not in visited):
                        visited.add((newR,newC))
                        d.append((newR,newC))
        if fCount == 0:
            return max(t,0)
        else:
            return -1
        
