class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        right = len(prices) - 1

        for left in range(len(prices) - 1, -1, -1):
            if prices[left] >= prices[right]:
                right = left
                continue

            max_profit = max(max_profit, prices[right] - prices[left])

        return max_profit

        