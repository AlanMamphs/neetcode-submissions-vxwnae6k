class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = defaultdict(int)
        l = 0
        res = 0
        for r, c in enumerate(s):
            counts[c] += 1
            while max(counts.values()) + k < (r - l + 1):
                counts[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)
        return res        