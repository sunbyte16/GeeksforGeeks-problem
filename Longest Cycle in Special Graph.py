class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        # code here
        n = len(adj)
        visited = [0] * n
        ans = -1
        timer = 0

        for start in range(n):
            if visited[start]:
                continue

            current = start
            path = {}

            while current != -1 and not visited[current]:
                visited[current] = 1
                path[current] = timer
                timer += 1

                current = adj[current][0] if adj[current] else -1

            if current != -1 and current in path:
                cycle_length = timer - path[current]
                ans = max(ans, cycle_length)

        return ans
