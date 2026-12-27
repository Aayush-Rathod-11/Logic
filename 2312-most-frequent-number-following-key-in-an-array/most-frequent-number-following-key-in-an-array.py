from collections import defaultdict

class Solution:
    def mostFrequent(self, nums: list[int], key: int) -> int:
        counts = defaultdict(int)
        best_target = 0
        best_count = 0

        for i in range(len(nums) - 1):
            if nums[i] == key:
                target = nums[i + 1]
                cnt = counts[target] + 1
                counts[target] = cnt
                if cnt > best_count:
                    best_count = cnt
                    best_target = target

        return best_target