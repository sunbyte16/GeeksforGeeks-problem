class Solution:
    def countSCC(self, adj):
        # code here
        n = len(adj)
        visited = [False] * n
        order = []

        # First DFS: calculate finishing order
        def dfs1(node):
            visited[node] = True

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    dfs1(neighbor)

            order.append(node)

        for i in range(n):
            if not visited[i]:
                dfs1(i)

        # Reverse the graph
        rev = [[] for _ in range(n)]

        for u in range(n):
            for v in adj[u]:
                rev[v].append(u)

        # Second DFS: count SCCs
        visited = [False] * n
        count = 0

        def dfs2(node):
            visited[node] = True

            for neighbor in rev[node]:
                if not visited[neighbor]:
                    dfs2(neighbor)

        for node in reversed(order):
            if not visited[node]:
                dfs2(node)
                count += 1

        return count
