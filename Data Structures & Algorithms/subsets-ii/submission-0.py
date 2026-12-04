class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        Result = [[]]
        cur = []
        def subsetter(i):
            nonlocal cur, Result, nums
            if i >= len(nums):
                return
            cur.append(nums[i])
            Result.append(cur.copy())
            subsetter(i+1)
            cur.pop()
            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            subsetter(i+1)
        subsetter(0)
        return Result
