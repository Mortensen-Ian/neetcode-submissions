class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # We can include or not include this number in the set.
        Result = [[]]
        current = []
        def subSetter(i):
            nonlocal Result, current, nums

            if i >= len(nums):
                return
            current.append(nums[i])
            Result.append(current.copy())
            subSetter(i+1)
            current.pop()
            subSetter(i+1)
        subSetter(0)
        return Result