class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        lc = {}
        for l in s:
            lc[l] = lc.get(l,0) + 1
        for l in t:
            if l not in lc or lc[l] == 0:
                return False
            lc[l] -= 1
        
        return True