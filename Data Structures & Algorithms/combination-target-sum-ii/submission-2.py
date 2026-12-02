class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        Result = []
        current = []
        candidates.sort()
        def dfs(i, n):
            nonlocal Result, candidates, current, target
            if n == target:
                Result.append(current.copy())
                return
            elif i >= len(candidates) or n > target:
                return
            else:
                current.append(candidates[i])
                dfs(i+1, n + current[-1])
                current.pop()
                while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                    i += 1
                dfs(i+1,n)
        dfs(0, 0)
        return Result