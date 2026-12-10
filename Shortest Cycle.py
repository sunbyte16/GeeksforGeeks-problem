from collections import deque

class Solution:
    def shortCycle(self, adj):
        n = len(adj)
        ans = float('inf')

        for start in range(n):
            dist = [-1] * n
            parent = [-1] * n

            q = deque([start])
            dist[start] = 0

            while q:
                node = q.popleft()

                if 2 * dist[node] + 1 >= ans:
                    continue

                for nei in adj[node]:
                    if dist[nei] == -1:
                        dist[nei] = dist[node] + 1
                        parent[nei] = node
                        q.append(nei)

                    elif parent[node] != nei:
                        ans = min(ans, dist[node] + dist[nei] + 1)

        return -1 if ans == float('inf') else ans
