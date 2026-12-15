class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = -1
        r = -1

        res = 0

        counts = defaultdict(int)

        while r + 1 < len(s):
            r += 1
            counts[s[r]] += 1
            if counts[s[r]] == 1:
                res = max(r - l, res)
            else:
                while counts[s[r]] != 1:
                    l += 1
                    counts[s[l]] -= 1
        return res