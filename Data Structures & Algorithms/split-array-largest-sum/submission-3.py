class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        S = 0
        M = 0

        for n in nums:
            S += n
            M = max(M, n)
        
        def canSplit(limit):
            count = 1
            curr = 0
            for n in nums:
                curr += n
                if curr > limit:
                    count += 1
                    if count > k:
                        return False
                    curr = n
            return True

        
        l = M
        r = S
        res = S
        while l <= r:
            m = l + (r - l) // 2
            if canSplit(m):
                res = min(res, m)
                r = m - 1
            else:
                l = m + 1
        
        return res
