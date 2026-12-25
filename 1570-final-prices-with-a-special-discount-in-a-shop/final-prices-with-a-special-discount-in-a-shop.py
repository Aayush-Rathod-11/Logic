class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        ans = prices.copy()
        stack: list[int] = []

        for i, p in enumerate(prices):
            while stack and prices[stack[-1]] >= p:
                ans[stack.pop()] -= p
            stack.append(i)

        return ans