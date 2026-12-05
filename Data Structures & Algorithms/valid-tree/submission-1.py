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

    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        self.parent = list(range(n))
        if len(edges) != n - 1:
            return False
        for u, v in edges:
            if not self.union(u, v):
                return False
        return True