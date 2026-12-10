class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        Result = []
        nums.sort()
        for i in range(len(nums)-2):
            if nums[i] > 0:
                break
            if i and nums[i] == nums[i - 1]:
                continue
            l = i + 1
            r = len(nums) - 1
            while l < r:
                cur = nums[i] + nums[l] + nums[r]
                if cur < 0:
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                elif cur > 0:
                    r -= 1
                    while r > l and nums[r] == nums[r+1]:
                        r -= 1
                else:
                    Result.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    r -= 1
                    while r > l and nums[r] == nums[r+1]:
                        r -= 1
        return Result