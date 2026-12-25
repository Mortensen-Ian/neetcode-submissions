class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        P = deque()
        A = deque()
        for r in range(len(heights)):
            P.append((r,-1))
            A.append((r,len(heights[0])))
        for c in range(len(heights[0])):
            A.append((len(heights),c))         
            P.append((-1,c))
        def bfs(d):
            dirs = [(0,1),(0,-1),(1,0),(-1,0)]
            resSet = set()
            while d:
                for _ in range(len(d)):
                    r,c = d.popleft()
                    for x, y in dirs:
                        newR = x+r
                        newC = y+c
                        if (newR >= 0 and newR < len(heights) and
                            newC >= 0 and newC < len(heights[0]) and
                            (newR,newC) not in resSet and

                            (r < 0 or r >= len(heights) or
                            c < 0 or c >= len(heights[0]) or 
                            heights[newR][newC] >= heights[r][c])):

                            resSet.add((newR,newC))
                            d.append((newR,newC))
            return resSet
        pSet = bfs(P)
        aSet = bfs(A)
        return list(pSet.intersection(aSet))

