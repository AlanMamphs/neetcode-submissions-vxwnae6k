class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l = max(weights)
        r = sum(weights)
        res = r
        while l <= r:
            m = l + (r - l) // 2

            total = 1
            curr = 0
            for w in weights:
                if curr + w <= m:
                    curr += w
                else:
                    total += 1
                    curr = w
            if total <= days:
                res = min(res, m)
                r = m - 1
            else:
                l = m + 1
        return res