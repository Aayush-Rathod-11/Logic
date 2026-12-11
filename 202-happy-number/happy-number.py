class Solution:
    def isHappy(self, n: int) -> bool:
        def next_sum(x: int) -> int:
            total = 0
            while x > 0:
                d = x % 10
                total += d * d
                x //= 10
            return total

        slow = n
        fast = next_sum(n)

        while fast != 1 and slow != fast:
            slow = next_sum(slow)
            fast = next_sum(next_sum(fast))

        return fast == 1