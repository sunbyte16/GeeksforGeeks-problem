from collections import deque

class Solution:
    def nodeLevel(self, adj, x):
        #code here
        V = len(adj)
        visited = [False] * V
        q = deque([(0, 0)])
        visited[0] = True

        while q:
            node, level = q.popleft()

            if node == x:
                return level

            for nei in adj[node]:
                if not visited[nei]:
                    visited[nei] = True
                    q.append((nei, level + 1))

        return -1
