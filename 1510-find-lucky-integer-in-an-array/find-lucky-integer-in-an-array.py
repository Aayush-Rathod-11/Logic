from collections import Counter

class Solution:
    def findLucky(self, arr: list[int]) -> int:
        counts = Counter(arr)
        best = -1

        for val, freq in counts.items():
            if val == freq and val > best:
                best = val

        return best