class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        hold = -prices[0]  # Max profit when currently holding a stock
        sold = 0           # Max profit when just sold a stock today
        rest = 0           # Max profit when resting (cooldown or idle without stock)
        
        for price in prices[1:]:
            prev_hold, prev_sold, prev_rest = hold, sold, rest
            
            hold = max(prev_hold, prev_rest - price)
            sold = prev_hold + price
            rest = max(prev_rest, prev_sold)
            
        return max(sold, rest)