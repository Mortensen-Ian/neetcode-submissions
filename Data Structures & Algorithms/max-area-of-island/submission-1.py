class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m = 0
        Rows = len(grid)
        Cols = len(grid[0])
        def dfs(row, col):
            if (row < 0 or row == Rows or
                col < 0 or col == Cols or
                grid[row][col] != 1):
                return 0
            grid[row][col] = 2
            return 1 + dfs(row+1,col) + dfs(row-1,col) + dfs(row,col+1) + dfs(row,col-1)
        
        for r in range(Rows):
            for c in range(Cols):
                m = max(m, dfs(r,c))
        return m