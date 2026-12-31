class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        n = len(s)
        if n < 3:
            return 0

        a, b = s[0], s[1]
        good = 0

        for i in range(2, n):
            c = s[i]
            if a != b and a != c and b != c:
                good += 1
            a, b = b, c

        return good