class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        Result = []
        stack = []
        def build(curLeft, curRight):
            if curLeft == curRight == n:
                Result.append("".join(stack))
                return
            if curRight < curLeft:
                stack.append(")")
                build(curLeft, curRight + 1)
                stack.pop()
            if curLeft < n:
                stack.append("(")
                build(curLeft + 1, curRight)
                stack.pop()
        build(0, 0)
        return Result