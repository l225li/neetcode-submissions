"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        _map = {}

        def dfs(node, _map):
            if not node:
                return None
            if node in _map:
                return _map[node]
            
            copy = Node(node.val)
            _map[node] = copy
            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei, _map))
            return copy
        
        return dfs(node, _map)
