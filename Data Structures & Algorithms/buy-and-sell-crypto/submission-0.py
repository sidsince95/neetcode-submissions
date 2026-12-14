class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        if len(prices ) < 2:
            return 0 
        

        min_price = prices[0]
        best_profit = 0 

        for day in range(1, len(prices)):
            price = prices[day]
            best_profit = max(best_profit, price - min_price)

            min_price = min(min_price, price)

        return best_profit


        