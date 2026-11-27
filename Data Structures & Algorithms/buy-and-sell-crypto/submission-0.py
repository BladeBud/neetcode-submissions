class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        min_p = prices[0]
        for i in range(1, len(prices)):
            new_profit = prices[i] - min_p
            profit = max(profit, new_profit)
            min_p = min(min_p, prices[i]) 
        return profit