class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        if s1 == s2:
            return True

        diff_i = diff_j = -1
        diffs = 0

        for i, (c1, c2) in enumerate(zip(s1, s2)):
            if c1 != c2:
                diffs += 1
                if diffs == 1:
                    diff_i = i
                elif diffs == 2:
                    diff_j = i
                else:
                    return False

        return diffs == 2 and s1[diff_i] == s2[diff_j] and s1[diff_j] == s2[diff_i]