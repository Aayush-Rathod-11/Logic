class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left_sum = 0

        for i, x in enumerate(nums):
            # right_sum == total - left_sum - x; equal to left_sum iff 2 * left_sum + x == total
            if left_sum * 2 + x == total:
                return i
            left_sum += x

        return -1