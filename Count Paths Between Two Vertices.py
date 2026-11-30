from collections import deque

class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        MOD = 10**9 + 7
        n = len(adj)

        indegree = [0] * n
        for i in range(n):
            for j in adj[i]:
                indegree[j] += 1

        queue = deque(i for i in range(n) if indegree[i] == 0)
        dp = [0] * n
        dp[u] = 1

        while queue:
            node = queue.popleft()

            for neighbor in adj[node]:
                dp[neighbor] = (dp[neighbor] + dp[node]) % MOD
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return dp[v]
