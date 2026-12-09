class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        fresh = 0

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    fresh += 1
        minute = 0
        dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        while fresh > 0:
            flag = False
            for i in range(n):
                for j in range(m):
                    if grid[i][j] == 2:
                        for dr, dc in dirs:
                            nr, nc = i + dr, j + dc
                            if (nr in range(n) and nc in range(m) and
                                grid[nr][nc] == 1):
                                grid[nr][nc] = 3
                                fresh -= 1
                                flag = True
            
            if not flag:
                return -1
            
            for i in range(n):
                for j in range(m):
                    if grid[i][j] == 3:
                        grid[i][j] = 2
            minute += 1
        return minute