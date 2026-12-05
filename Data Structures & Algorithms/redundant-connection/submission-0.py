class Solution:
    def __init__(self):
        self.parent = []
    def union(self, a, b):
        aa = self.find(a)
        ab = self.find(b)
        if aa == ab:
            return False
        else:
            self.parent[aa] = ab
            return True
    def find(self, a):
        i = a
        while i != self.parent[i]:
            i = self.parent[i]
        return i
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        self.parent = list(range(n + 1))
        for u, v in edges:
            if not self.union(u, v):
                return [u, v]
                