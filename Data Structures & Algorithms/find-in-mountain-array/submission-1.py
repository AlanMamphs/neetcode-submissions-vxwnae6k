class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        l = 1
        r = mountainArr.length() - 2

        tip = -1
        class MountainCache(dict):
            def __missing__(self, k):
                val = self[k] = mountainArr.get(k)
                return val

        cache = MountainCache()
        while l <= r:
            m = l + (r - l) // 2
            
            if cache[m - 1] < cache[m] > cache[m + 1]:
                tip = m
                break
            if cache[m - 1] < cache[m] < cache[m + 1]:
                l = m + 1
            else:
                r = m - 1
        for l, r, order in ((0, tip, 'asc'), (tip, mountainArr.length() - 1, 'desc')):
            while l <= r:
                m = l + (r - l) // 2

                if cache[m] == target:
                    return m
                if cache[m] < target:
                    if order == 'asc':
                        l = m + 1
                    else:
                        r = m - 1
                else:
                    if order == 'desc':
                        l = m + 1
                    else:
                        r = m - 1
        return - 1