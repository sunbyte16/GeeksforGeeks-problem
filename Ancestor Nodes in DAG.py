class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        # code here
        n = len(adj)
        ancestors = [[] for _ in range(n)]

        for u in range(n):
            visited = [False] * n
            stack = list(adj[u])

            while stack:
                node = stack.pop()

                if visited[node]:
                    continue

                visited[node] = True
                ancestors[node].append(u)

                for neighbor in adj[node]:
                    if not visited[neighbor]:
                        stack.append(neighbor)

        for arr in ancestors:
            arr.sort()

        return ancestors
