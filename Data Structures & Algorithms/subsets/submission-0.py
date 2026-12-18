class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        cur_subset = []
        used = [False] * len(nums)
        subsets = []
        self.subset_helper(nums, cur_subset, used, subsets, 0)
        return subsets
        
    def subset_helper(self, nums, cur_subset, used, subsets, start):
        subsets.append(cur_subset.copy())
        for i in range(start, len(nums)):
            if not used[i]:
                used[i] = True
                cur_subset.append(nums[i])
                self.subset_helper(nums, cur_subset, used, subsets, i)
                used[i] = False
                cur_subset.pop()