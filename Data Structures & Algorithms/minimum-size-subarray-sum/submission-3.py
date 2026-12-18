class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        curr = 0
        min_window = float('inf')

        for r, c in enumerate(nums):
            curr += c
            while curr >= target:
                min_window = min(min_window, r - l + 1)
                curr -= nums[l]
                l += 1
        return min_window if min_window <= len(nums) else 0 

