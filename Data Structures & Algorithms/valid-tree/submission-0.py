class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        ## Create adjacency list
        adj = [[] for _ in range(n)]
        for i,j in edges:
            adj[i].append(j)
            adj[j].append(i)

        def dfs(curNode, visited, prev, count):
            if curNode in visited:
                return False
            visited.add(curNode)
            count[0] += 1
            for node in adj[curNode]:
                if node != prev and not dfs(node, visited, curNode, count):
                    return False
            visited.remove(curNode)
            return True
        
        count = [0]
        if n == 1:
            return True
        bob = dfs(0, set(), -1, count)
        print(count)
        return bob and count[0] == n