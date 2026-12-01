class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        Result = []
        current = []
        def dfs(i, n):
            nonlocal Result, current, nums, target
            if i >= len(nums) or n > target:
                return
            elif n == target:
                Result.append(current.copy())
                return

            current.append(nums[i])            
            dfs(i, n + nums[i])
            current.pop()
            dfs(i + 1, n)
        dfs(0, 0)
        return Result            