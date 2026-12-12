from collections import defaultdict

class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        counts = defaultdict(int)
        pairs = 0

        for x in nums:
            # Each prior occurrence of `x` pairs with this index `j > i`
            cnt = counts[x]
            pairs += cnt
            counts[x] = cnt + 1

        return pairs