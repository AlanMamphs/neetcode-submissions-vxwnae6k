class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        S = 0
        M = 0

        for n in nums:
            S += n
            M = max(M, n)
        
        l = M
        r = S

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
        
        res = S

        while l <= r:
            m = l + (r - l) // 2
            if canSplit(m):
                res = min(m, res)
                r = m - 1
            else:
                l += 1
        
        return res