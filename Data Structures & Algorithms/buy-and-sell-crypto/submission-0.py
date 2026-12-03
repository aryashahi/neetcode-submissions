class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_buy = prices[0]
        max_profit = 0

        # Find the minimum buying price
        for price in prices:
            min_buy = min(price, min_buy)

        # Calculate profit if we sell today
            profit = price - min_buy
        # Update max profit 
            max_profit = max(profit, max_profit)

        return max_profit
        
    