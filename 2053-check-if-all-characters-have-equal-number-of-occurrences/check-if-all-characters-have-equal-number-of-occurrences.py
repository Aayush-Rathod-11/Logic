class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        counts = [0] * 26
        for ch in s:
            counts[ord(ch) - 97] += 1

        target = 0
        for cnt in counts:
            if cnt:
                if target == 0:
                    target = cnt
                elif cnt != target:
                    return False

        return True