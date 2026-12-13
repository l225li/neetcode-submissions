class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n
    def union(self, a, b):
        aa = self.find(a)
        ab = self.find(b)
        if aa == ab:
            return False
        if self.rank[aa] < self.rank[ab]:
            aa, ab = ab, aa
        self.rank[aa] += self.rank[ab]
        self.parent[ab] = aa
        return True
    def find(self, a):
        i = a 
        while i != self.parent[i]:
            i = self.parent[i]
        return i
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        dsu = DSU(n)
        edges = []
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                edges.append((dist, i, j))
        
        edges.sort()
        res = 0
        for dist, u, v in edges:
            if dsu.union(u, v):
                res += dist
        return res