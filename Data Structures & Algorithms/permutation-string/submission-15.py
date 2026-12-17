class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count_s1 = defaultdict(int)
        count_s2 = defaultdict(int)
        
        for c in s1:
            count_s1[c] += 1
        
        l = 0

        for r, c in enumerate(s2):
            count_s2[c] += 1

            if (r - l + 1) > len(s1):
                count_s2[s2[l]] -= 1
                l += 1
            
            if count_s1.items() <= count_s2.items():
                return True
        
        return False