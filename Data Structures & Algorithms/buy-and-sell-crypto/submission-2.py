"""
is O(n2) useless version hhhh
"""
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if (n == 1 or n ==0) :
            return 0
        buy = prices[0]
        sell = max(prices[1:n])
        profit = sell-buy
        max_profit = profit
        print(profit)
        for i in range(1 , len(prices)) :
            buy = prices[i]
            sell = max(prices[i:n])
            profit = sell - buy
            print(profit)
            if (profit > max_profit) :
                max_profit = profit
        return max_profit        




        