class Solution:
    def preProcess(self, n, edges):
        adj = [[] for _ in range(n)]
        for to, fr in edges:
            adj[to].append(fr)
            adj[fr].append(to)
        return adj
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = self.preProcess(n, edges)
        visited = set()
        def dfs(curNode):
            if curNode in visited:
                return
            visited.add(curNode)
            for newNode in adj[curNode]:
                dfs(newNode)
        
        count = 0
        for i in range(n):
            if i not in visited:
                count+=1
                dfs(i)
        return count
