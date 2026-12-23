class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        # Constraints: 1950 <= birthi < deathi <= 2050 (101 years: indices 0..100)
        delta = [0] * 101

        for birth, death in logs:
            delta[birth - 1950] += 1
            delta[death - 1950] -= 1

        max_pop = 0
        max_year = 1950
        curr = 0

        for offset, d in enumerate(delta):
            curr += d
            if curr > max_pop:
                max_pop = curr
                max_year = 1950 + offset

        return max_year