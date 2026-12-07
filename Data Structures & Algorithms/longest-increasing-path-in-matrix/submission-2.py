class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix:
            return 0

        res = 0
        y, x = len(matrix), len(matrix[0])
        memo = [[0] * x for _ in range(y)]

        for row in range(y):
            for col in range(x):
                res = max(res, self.dfs(row, col, matrix, memo))

        return res

    def dfs(self, row, col, matrix, memo):
        if memo[row][col] != 0:
            return memo[row][col]
        # default of 1 since we are on a single cell
        max_path = 1
        neighbors = [(row+1, col), (row-1, col), (row, col+1), (row, col-1)]
        for nei_y, nei_x in neighbors:
            if (self.is_within_bounds(nei_y, nei_x, matrix)
                and matrix[nei_y][nei_x] > matrix[row][col]):
                # max of cur longest path or 1 + the longest path of our neighbors
                max_path = max(max_path, 1 + self.dfs(nei_y, nei_x, matrix, memo))

        memo[row][col] = max_path
        return max_path

    def is_within_bounds(self, row, col, matrix):
        return row >= 0 and col >= 0 and row < len(matrix) and col < len(matrix[0])
        