class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        q = deque()
        for i, n in enumerate(nums):
            while q and q[-1][0] <= n:
                q.pop()
            q.append((n, i))
            if i + 1 < k:
                continue
            while q and q[0][1] < (i - k + 1):
                q.popleft()
            res.append(q[0][0])
        
        return res