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
    
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        self.parent = list(range(n))
        count = n
        for u, v in edges:
            if self.union(u, v):
                count -= 1
        return count