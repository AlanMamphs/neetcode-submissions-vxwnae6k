class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ''
        
        count_t = defaultdict(int)

        for c in t:
            count_t[c] += 1
        
        need = len(count_t)
        have = 0
        l = 0
        
        res = ''
        count_s = defaultdict(int)

        for r, c in enumerate(s):
            if c in count_t:
                count_s[c] += 1
                if count_t[c] == count_s[c]:
                    have += 1
            
            while have == need:
                if not res or len(res) > (r - l + 1):
                    res = s[l:r+1]
                if s[l] in count_t:
                    count_s[s[l]] -= 1
                    if count_s[s[l]] < count_t[s[l]]:
                        have -= 1
                l += 1
        

        return res