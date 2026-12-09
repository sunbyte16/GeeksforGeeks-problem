import heapq

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        # code here
        n = len(adj)
        ans = float('inf')

        for u in range(n):
            for v, w in adj[u]:
                if u >= v:
                    continue

                dist = [float('inf')] * n
                dist[u] = 0
                pq = [(0, u)]

                while pq:
                    d, node = heapq.heappop(pq)

                    if d != dist[node]:
                        continue

                    if d + w >= ans:
                        continue

                    if node == v:
                        ans = min(ans, d + w)
                        break

                    for nei, wt in adj[node]:
                        if (node == u and nei == v and wt == w):
                            continue

                        nd = d + wt
                        if nd < dist[nei]:
                            dist[nei] = nd
                            heapq.heappush(pq, (nd, nei))

        return ans
