class Solution:
    def isEulerCircuit(self, adj):
        # code here
        n = len(adj)

        # Find a vertex with at least one edge
        start = -1
        for i in range(n):
            if adj[i]:
                start = i
                break

        # No edges: Eulerian circuit
        if start == -1:
            return 2

        # Check connectivity of all non-isolated vertices
        visited = [False] * n
        stack = [start]
        visited[start] = True

        while stack:
            node = stack.pop()

            for nei in adj[node]:
                if not visited[nei]:
                    visited[nei] = True
                    stack.append(nei)

        for i in range(n):
            if adj[i] and not visited[i]:
                return 0

        # Count vertices with odd degree
        odd = sum(len(adj[i]) % 2 for i in range(n))

        if odd == 0:
            return 2
        elif odd == 2:
            return 1
        else:
            return 0
