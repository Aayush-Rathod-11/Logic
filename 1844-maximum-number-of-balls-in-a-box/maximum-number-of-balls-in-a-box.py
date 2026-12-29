class Solution:
    def countBalls(self, lowLimit: int, highLimit: int) -> int:
        # For standard constraints (highLimit <= 10^5), max digit sum is 45 (99999 -> 45)
        boxes = [0] * 46

        def digit_sum(x: int) -> int:
            s = 0
            while x:
                s += x % 10
                x //= 10
            return s

        curr = digit_sum(lowLimit)
        boxes[curr] += 1
        best = boxes[curr]

        for num in range(lowLimit + 1, highLimit + 1):
            # Incremental digit sum: trailing 9s drop by 9 each, next digit increments by 1
            if num % 10 == 0:
                x = num
                delta = 1
                while x % 10 == 0:
                    delta -= 9
                    x //= 10
                curr += delta
            else:
                curr += 1

            cnt = boxes[curr] + 1
            boxes[curr] = cnt
            if cnt > best:
                best = cnt

        return best