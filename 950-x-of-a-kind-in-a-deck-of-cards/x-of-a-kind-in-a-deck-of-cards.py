from collections import Counter
from functools import reduce
from math import gcd

class Solution:
    def hasGroupsSizeX(self, deck: list[int]) -> bool:
        counts = Counter(deck).values()
        return reduce(gcd, counts) > 1