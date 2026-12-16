class Solution:
    def countLargestGroup(self, n: int) -> int:
        # For n <= 10^4 (standard constraint), max digit sum is 36 (9999 -> 36)
        groups = [0] * 37
        max_size = 0

        for i in range(1, n + 1):
            s = 0
            x = i
            while x > 0:
                s += x % 10
                x //= 10
            groups[s] += 1
            if groups[s] > max_size:
                max_size = groups[s]

        return sum(1 for cnt in groups if cnt == max_size)