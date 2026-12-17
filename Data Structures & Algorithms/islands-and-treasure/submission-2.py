class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        visited = set()
        d = deque([])
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    d.append((r,c))
                    visited.add((r,c))
        counted = 0

        while d:
            for _ in range(len(d)):
                r, c = d.popleft()
                grid[r][c] = counted
                
                for x,y in dirs:
                    if (x+r >= 0 and x+r<len(grid) and 
                        y+c >=0 and y+c<len(grid[0]) and
                        grid[x+r][y+c] == INF and (x+r,y+c) not in visited):
                        visited.add((x+r,y+c))
                        d.append((x+r,y+c))
            counted+=1