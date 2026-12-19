from collections import Counter

class Solution:
    def countKDifference(self, nums: list[int], k: int) -> int:
        freq = Counter(nums)
        pairs = 0

        for x, cnt in freq.items():
            # Count unordered pairs once via x + k so (x, x - k) is not double-counted
            pairs += cnt * freq.get(x + k, 0)

        return pairs