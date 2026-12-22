class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        left_min = float('inf')

        for p in prices:
            res = max(res, p - left_min)
            left_min = min(left_min, p)
        
        return res