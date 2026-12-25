class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ''
        
        count_t = defaultdict(int)

        for c in t:
            count_t[c] += 1
        
        count_s = defaultdict(int)

        need = len(count_t)
        have = 0
        l = 0
        res = ''

        for r, c in enumerate(s):
            count_s[c] += 1
            if count_s[c] == count_t[c]:
                have += 1
            
            while have == need:
                if not res or len(res) > (r - l + 1):
                    res = s[l:r+1]
                if count_s[s[l]] == count_t[s[l]]:
                    have -= 1
                count_s[s[l]] -= 1
                l += 1
        
        return res

