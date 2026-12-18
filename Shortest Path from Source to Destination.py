import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        # code here
        n = len(adj)
        INF = float('inf')

        # Dijkstra from source
        dist = [INF] * (n + 1)
        dist[src] = 0
        pq = [(0, src)]

        while pq:
            d, u = heapq.heappop(pq)

            if d != dist[u]:
                continue

            for v, w in adj[u - 1]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        if dist[dest] == INF:
            return [-1]

        # Dijkstra from destination (reverse graph)
        rev = [[] for _ in range(n + 1)]
        for u in range(1, n + 1):
            for v, w in adj[u - 1]:
                rev[v].append((u, w))

        remaining = [INF] * (n + 1)
        remaining[dest] = 0
        pq = [(0, dest)]

        while pq:
            d, u = heapq.heappop(pq)

            if d != remaining[u]:
                continue

            for v, w in rev[u]:
                nd = d + w
                if nd < remaining[v]:
                    remaining[v] = nd
                    heapq.heappush(pq, (nd, v))

        # Greedily construct lexicographically smallest shortest path
        path = [src]
        u = src

        while u != dest:
            candidates = []

            for v, w in adj[u - 1]:
                if dist[u] + w + remaining[v] == dist[dest]:
                    candidates.append(v)

            if not candidates:
                return [-1]

            u = min(candidates)
            path.append(u)

        return path
