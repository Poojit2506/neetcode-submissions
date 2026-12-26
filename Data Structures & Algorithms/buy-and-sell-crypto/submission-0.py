class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_prices = prices[0]
        profit = 0

        for i in prices:
            if i<min_prices:
                min_prices = i
            elif profit < i-min_prices:
                profit = i-min_prices
            else:
                continue
        
        return profit