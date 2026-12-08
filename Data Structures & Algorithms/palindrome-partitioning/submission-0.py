class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def isPalindrome(left, right):
            for i in range(right - left):
                if s[left + i] != s[right - i]:
                    return False
            return True
        Result = []
        cur = []
        def part(lastPart, i):
            if i >= len(s):
                if lastPart == i:
                    Result.append(cur.copy())
                return
            if isPalindrome(lastPart, i):
                cur.append(s[lastPart:i+1])
                part(i+1, i+1)
                cur.pop()
            part(lastPart, i+1)
        part(0, 0)
        return Result
        
