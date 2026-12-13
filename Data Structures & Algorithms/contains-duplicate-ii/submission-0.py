class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        indexes = defaultdict(list)

        for i, n in enumerate(nums):
            if indexes[n]:
                for j in indexes[n]:
                    if abs(i - j) <= k:
                        return True
            indexes[n].append(i)
        
        return False
