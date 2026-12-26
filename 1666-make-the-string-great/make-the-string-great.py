class Solution:
    def makeGood(self, s: str) -> str:
        stack: list[str] = []
        append = stack.append
        pop = stack.pop

        for ch in s:
            if stack and abs(ord(stack[-1]) - ord(ch)) == 32:
                pop()
            else:
                append(ch)

        return "".join(stack)