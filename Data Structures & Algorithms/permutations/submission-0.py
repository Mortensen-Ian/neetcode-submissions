class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        Result = []
        cur = []
        def permutation(remaining):
            nonlocal cur, Result
            if not remaining:
                Result.append(cur.copy())
            for i in range(len(remaining)):
                cur.append(remaining[i])
                permutation(remaining[0:i] + remaining[i+1:])
                cur.pop()
        permutation(nums)
        return Result
