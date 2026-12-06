class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        visited = {}
        for y in range(len(matrix)):
            for x in range(len(matrix[0])):
                if (y, x) not in visited:
                    self.increasing_path_helper(matrix, visited, y, x)
            
        return max(visited.values())

        
    def increasing_path_helper(self, matrix, visited, y, x):
        # might be a trick where when we visit and explore each cell, we then add val
        # of the longest path from that cell to the visited
        # so if any neighbors less than come back to it and want to explore, we can exit early
        # by getting the longest path available from that already visited cell
        neighbors = [(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
        neighbor_max = 0
        for nei_y, nei_x in neighbors:
            if (nei_y >= 0 and nei_x >= 0 and nei_y < len(matrix) and nei_x < len(matrix[0]) 
                and matrix[nei_y][nei_x] > matrix[y][x]):
                if (nei_y, nei_x) in visited:
                    # we get the longest path here
                    neighbor_max = max(neighbor_max, visited[(nei_y, nei_x)])
                else:
                    # we need to actually explore and see what the longest path is for this
                    # neighbor
                    self.increasing_path_helper(matrix, visited, nei_y, nei_x)
                    neighbor_max = max(neighbor_max, visited[(nei_y, nei_x)])
        visited[(y, x)] = 1 + neighbor_max
