from math import isqrt

class Solution:
    def isThree(self, n: int) -> bool:
        if n < 4:
            return False

        r = isqrt(n)
        if r * r != n:
            return False

        # For n = r^2, n has 3 positive divisors iff r is prime
        if r < 2:
            return False
        if r == 2:
            return True
        if r % 2 == 0:
            return False

        for d in range(3, isqrt(r) + 1, 2):
            if r % d == 0:
                return False

        return True