class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        n = len(adj)
        color = [0] * n

        def dfs(node):
            color[node] = 1

            for neighbor in adj[node]:
                if color[neighbor] == 1:
                    return True

                if color[neighbor] == 0:
                    if dfs(neighbor):
                        return True

            color[node] = 2
            return False

        for i in range(n):
            if color[i] == 0:
                if dfs(i):
                    return True

        return False
