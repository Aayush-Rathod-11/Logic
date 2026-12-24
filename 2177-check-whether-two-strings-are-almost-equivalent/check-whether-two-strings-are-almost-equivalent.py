class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        diff = [0] * 26

        for c1, c2 in zip(word1, word2):
            diff[ord(c1) - 97] += 1
            diff[ord(c2) - 97] -= 1

        for d in diff:
            if d > 3 or d < -3:
                return False

        return True