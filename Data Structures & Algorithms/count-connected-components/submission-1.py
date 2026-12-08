class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parents = list(range(n))
        size = [1] * n
        return self.union_find(edges, size, parents)

    def union_find(self, edges, size, parents) -> int:
        components = len(parents)
        for u, v in edges:
            if self.union(u, v, size, parents):
                components -= 1
        return components

    # find the parent of the node passed
    def find(self, node, parents):
        # find the top most parent
        if parents[node] != node:
            parents[node] = self.find(parents[node], parents)
        return parents[node]

    def union(self, u, v, size, parents):
        root_u, root_v = self.find(u, parents), self.find(v, parents)
        # checking if already connected
        if root_u == root_v:
            return False

        # if not connected, union them by size, attaching the smaller
        # component to the larger one to keep the tree flat
        if size[root_v] > size[root_u]:
            # if root_v is bigger, swap them so root_u is always the larger
            root_u, root_v = root_v, root_u
        
        # attaching the smaller root_v to the parent root_u
        parents[root_v] = root_u
        # for the larger parent, add the size of what root_v is
        size[root_u] += size[root_v]
        return True
