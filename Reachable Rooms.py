class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        # code here
        adj = [[] for _ in range(n)]
        rev = [[] for _ in range(n)]

        for u, v in gates:
            u -= 1
            v -= 1
            adj[u].append(v)
            rev[v].append(u)

        # First pass: find finishing order
        visited = [False] * n
        order = []

        for start in range(n):
            if visited[start]:
                continue

            stack = [(start, 0)]
            visited[start] = True

            while stack:
                node, i = stack[-1]

                if i < len(adj[node]):
                    nei = adj[node][i]
                    stack[-1] = (node, i + 1)

                    if not visited[nei]:
                        visited[nei] = True
                        stack.append((nei, 0))
                else:
                    order.append(node)
                    stack.pop()

        # Second pass: identify SCCs
        comp = [-1] * n
        sizes = []
        comp_count = 0

        for start in reversed(order):
            if comp[start] != -1:
                continue

            stack = [start]
            comp[start] = comp_count
            size = 0

            while stack:
                node = stack.pop()
                size += 1

                for nei in rev[node]:
                    if comp[nei] == -1:
                        comp[nei] = comp_count
                        stack.append(nei)

            sizes.append(size)
            comp_count += 1

        # Find SCCs with outgoing edges
        outdegree = [False] * comp_count

        for u, v in gates:
            u -= 1
            v -= 1

            if comp[u] != comp[v]:
                outdegree[comp[u]] = True

        # Count sink SCCs
        sinks = [
            i for i in range(comp_count)
            if not outdegree[i]
        ]

        if len(sinks) != 1:
            return 0

        return sizes[sinks[0]]
