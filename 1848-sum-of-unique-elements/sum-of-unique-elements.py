from collections import Counter

class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        return sum(val for val, freq in Counter(nums).items() if freq == 1)