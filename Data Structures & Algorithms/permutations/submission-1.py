class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        perms = []
        cur_perm_ind = [False] * len(nums)
        cur_perm = []
        self.permute_helper(nums, perms, cur_perm, cur_perm_ind)
        return perms

    def permute_helper(self, nums, perms, cur_perm, cur_perm_ind):
        if len(cur_perm) == len(nums):
            # need to make a copy since backtracking will make all these []
            # due to memory refs
            perms.append(cur_perm.copy())
        else:
            # explore each possible decision that can be made at the current state
            # Need to explore all nums except the ones that have already
            # been used in the cur_perm
            for i in range(len(nums)):
                if not cur_perm_ind[i]:
                    cur_perm_ind[i] = True
                    cur_perm.append(nums[i])
                    # dfs
                    self.permute_helper(nums, perms, cur_perm, cur_perm_ind)
                    # backtrack
                    cur_perm_ind[i] = False
                    cur_perm.pop()