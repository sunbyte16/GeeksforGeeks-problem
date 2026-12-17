class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        # code here
        if len(edges) != V - 1:
            return False

        parent = list(range(V))
        rank = [0] * V

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra = find(a)
            rb = find(b)

            if ra == rb:
                return False

            if rank[ra] < rank[rb]:
                ra, rb = rb, ra

            parent[rb] = ra

            if rank[ra] == rank[rb]:
                rank[ra] += 1

            return True

        for u, v in edges:
            if not union(u, v):
                return False

        return True
