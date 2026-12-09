class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n, m = len(grid), len(grid[0])
        visit = set()
        q = deque()
        dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    q.append((i, j))
                    visit.add((i, j))
        
        dist = 0
        while q:
            size = len(q)
            for _ in range(size):
                r, c = q.popleft()
                grid[r][c] = dist
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in visit and grid[nr][nc] != -1:
                        visit.add((nr, nc))
                        q.append((nr, nc))
            dist += 1