from collections import deque
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        # Ture if,
            # Each edge has one endpoint in each group
            # Basically if a node has a list of neighbors, there cannot be 
            # any seperating edges between those neighbors, as that would make them 
            # in different groups
        nodes_to_visit = set(range(len(graph)))
        visited_nodes = {}
        

        while nodes_to_visit:
            cur_node = nodes_to_visit.pop()
            visited_nodes[cur_node] = 0
            next_nodes = deque([cur_node])
            while next_nodes:
                next_node = next_nodes.popleft()
                cur_group = visited_nodes[next_node]
                for nei in graph[next_node]:
                    if nei in visited_nodes:
                        if visited_nodes[nei] == cur_group:
                            return False
                    else:
                        visited_nodes[nei] = 1 - cur_group
                        nodes_to_visit.remove(nei)
                        next_nodes.append(nei)




        return True
