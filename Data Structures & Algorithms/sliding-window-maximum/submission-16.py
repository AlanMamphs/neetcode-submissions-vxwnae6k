class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        r = 0
        max_window = deque()
        res = []
        for r, n in enumerate(nums):
            while max_window and max_window[-1][1] <= n:
                max_window.pop()
            while max_window and max_window[0][0] < (r + 1 - k):
                max_window.popleft()
            max_window.append([r, n])
            if (r + 1) >= k:
                res.append(max_window[0][1])
        
        return res



