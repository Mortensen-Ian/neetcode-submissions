"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited = dict()
        def dfs(cur, prev):
            if not cur:
                return None
            newNode = Node(cur.val, [])
            visited[cur] = newNode
            neighbors = []
            for n in cur.neighbors:
                if n not in visited:
                    newNeighbor = dfs(n, newNode)
                    if newNeighbor:
                        neighbors.append(newNeighbor)
                else:
                    neighbors.append(visited[n])
            if prev and prev not in neighbors:
                neighbors.append(prev)
            newNode.neighbors = neighbors
            return newNode
            
        return dfs(node, None)