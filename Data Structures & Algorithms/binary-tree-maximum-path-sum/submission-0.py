# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        return self.max_path_sum_helper(root)[1]

    def max_path_sum_helper(self, root):
        # Base case is None, we just return 0
        if not root:
            return (0, float('-inf'))
        
        # This just gives the max sum for a path top down, not lower to upper
        # Fix for this, if a path is non-negative, connect it
        # also root could be negative so it cannot always include the root

        # need to explore the children first for this
        # check if children's max pathis greater than the cur's max path, 
        # if so, then the children's max path is our cur_max_sum

        # for the cur node, you explore both the left and right path's
        # if both are greater than 0, you add both, if either are negative, you do
        # do not add it

        # we need to return a tuple to the root of a max_branch_up which is the best
        # single line path ending at the root
        # And a best_overall which is the best complete path anywhere inside the
        # root's subtree

        left_branch, left_best = self.max_path_sum_helper(root.left)
        right_branch, right_best = self.max_path_sum_helper(root.right)

        max_branch_up = root.val + max(0, left_branch, right_branch)
        best_overall = max(left_best, right_best, root.val + max(0, left_branch) 
                        + max(0, right_branch))

        return (max_branch_up, best_overall)
        