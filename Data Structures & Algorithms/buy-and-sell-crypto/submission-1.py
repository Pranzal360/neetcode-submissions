class Solution:
    def maxProfit(self, prices: List[int]) -> int:
      buy = prices[0]  
      profit = 0;
      for index,price in enumerate(prices):
        if price < buy:
          buy = price;
        counter = index+1
        while counter < len(prices):
          sell = prices[counter]
          profit = max(sell-buy,profit)
          counter+=1;
      return profit