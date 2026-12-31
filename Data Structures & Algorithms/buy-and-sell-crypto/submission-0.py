class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0

        min_price = prices[0]
        max_profit = 0
        buy_day = 0
        sell_day = 0
        temp_buy_day = 0

        for i in range(1, len(prices)):
            if prices[i] < min_price:
                min_price = prices[i]
                temp_buy_day = i
            elif prices[i] - min_price > max_profit:
                max_profit = prices[i] - min_price
                buy_day = temp_buy_day
                sell_day = i

        return max_profit