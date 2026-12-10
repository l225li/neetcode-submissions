class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((v, w))
        dist = {node: float('inf') for node in range(1, n + 1)}
        q = deque([(k, 0)])
        dist[k] = 0

        while q:
            node, time = q.popleft()
            for nei, t in adj[node]:
                if time + t < dist[nei]:
                    dist[nei] = time + t
                    q.append((nei, time + t))
        
        res = max(dist.values())
        return res if res != float('inf') else -1