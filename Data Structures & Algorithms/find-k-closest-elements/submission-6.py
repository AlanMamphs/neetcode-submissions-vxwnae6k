class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l = 0
        r = len(arr) - k

        while l < r:
            m = l + (r - l) // 2

            left = arr[m]
            right = arr[m + k]

            if right < x:
                l = m + 1
            elif x < left:
                r = m
            else:
                if abs(left - x) > abs(right - x):
                    l = m + 1
                else:
                    r = m

        return arr[l:l + k]
