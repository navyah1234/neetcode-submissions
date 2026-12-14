class Solution:
    def maxProfit(self, prices: List[int]) -> int:
    #store the changes in a map and then pick the biggest one 
        max_change = 0
        start = 0
        for i in range(start, len(prices)):
            for j in range (i+1, len(prices)):
                if ((prices[j] - prices[i]) > max_change):
                    max_change = prices[j] - prices[i]

        return max_change
    


