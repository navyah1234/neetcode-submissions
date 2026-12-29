class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 
        profit = 0

        for r in range(len(prices)):
            # if left is greater than right, move left over 
            if prices[l] > prices[r]:
                l = r
        # if left is less than right then store profit as (right-left)
        #then increment right and check than profit until true  
            elif (prices[l] < prices[r]):
                temp = prices[r] - prices[l]
                if temp > profit:
                    profit = temp

                
        return profit

        
        