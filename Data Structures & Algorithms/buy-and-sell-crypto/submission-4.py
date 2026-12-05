"""
the best version
"""
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if (n == 1 or n ==0) :
            return 0
        lowest_so_far = prices[0]
        max_profit = 0
        for i in range(1 , len(prices)) :
            if lowest_so_far > prices[i] :
                lowest_so_far = prices[i]
            profit = prices[i] - lowest_so_far
            max_profit = max(profit,max_profit)
        return max_profit        




        