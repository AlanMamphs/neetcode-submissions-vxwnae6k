class Cache(dict):
    def __init__(self, factory):
        self.factory = factory

    def __missing__(self, key):
        self[key] = self.factory.get(key)
        return self[key]

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        cache = Cache(mountainArr)
        l = 1
        r = mountainArr.length() - 2
        peak = -1

        while l <= r:
            m = l + (r - l) // 2

            if cache[m - 1] < cache[m] > cache[m + 1]:
                peak = m
                break
            
            elif cache[m-1] > cache[m]:
                r = m - 1
            else:
                l = m + 1
        
        for l, r, asc in ((0, peak, True), (peak + 1, mountainArr.length() - 1, False)):
            while l <= r:
                m = l + (r - l) // 2
                if cache[m] == target:
                    return m
                elif (cache[m] < target) == asc:
                    l = m + 1
                else:
                    r = m - 1
        return -1

        