class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l = 0
        r = 0
        for w in weights:
            l = max(l, w)
            r += w
        capacity = r
        while l <= r:
            m = l + (r - l) // 2
            days_at_m = 1
            curr = 0
            for w in weights:
                if curr + w <= m:
                    curr += w
                else:
                    days_at_m += 1
                    curr = w
            if days_at_m <= days:
                capacity = min(capacity, m)
                r = m - 1
            else:
                l = m + 1
        return capacity