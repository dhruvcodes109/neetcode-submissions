class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        
        lenn = len(prices)
        pro = 0

        for r in range(lenn):
            while prices[r] < prices[l]:
                
                l += 1
            prof = prices[r] - prices[l]
            pro = max(pro, prof)

        return pro
            