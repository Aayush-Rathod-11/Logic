class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowels = frozenset("aeiouAEIOU")
        half = len(s) >> 1
        diff = 0

        for i in range(half):
            diff += (s[i] in vowels) - (s[i + half] in vowels)

        return diff == 0