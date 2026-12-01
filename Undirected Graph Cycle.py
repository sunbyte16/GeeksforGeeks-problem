class Solution:
    def isCycle(self, adj):
        # code here
        n = len(adj)
        visited = [False] * n

        for start in range(n):
            if visited[start]:
                continue

            stack = [(start, -1)]
            visited[start] = True

            while stack:
                node, parent = stack.pop()

                for neighbor in adj[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append((neighbor, node))
                    elif neighbor != parent:
                        return True

        return False
