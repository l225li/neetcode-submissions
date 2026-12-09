class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        n, m = len(heights), len(heights[0])
        pac, atl = set(), set()

        def dfs(r, c, visit, prev):
            if not r in range(n) or not c in range(m) or (r, c) in visit or heights[r][c] < prev:
                return
            
            visit.add((r, c))
            dfs(r + 1, c, visit, heights[r][c])
            dfs(r - 1, c, visit, heights[r][c])
            dfs(r, c + 1, visit, heights[r][c])
            dfs(r, c - 1, visit, heights[r][c])

        for c in range(m):
            dfs(0, c, pac, 0)
            dfs(n - 1, c, atl, 0)
        
        for r in range(n):
            dfs(r, 0, pac, 0)
            dfs(r, m - 1, atl, 0)
        
        res = []

        for r in range(n):
            for c in range(m):
                if (r, c) in pac and (r, c) in atl:
                    res.append([r, c])
        return res