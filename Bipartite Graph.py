from collections import deque

class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here
        n = len(adj)
        color = [-1] * n

        for start in range(n):
            if color[start] != -1:
                continue

            queue = deque([start])
            color[start] = 0

            while queue:
                node = queue.popleft()

                for neighbor in adj[node]:
                    if color[neighbor] == -1:
                        color[neighbor] = 1 - color[node]
                        queue.append(neighbor)

                    elif color[neighbor] == color[node]:
                        return False

        return True
