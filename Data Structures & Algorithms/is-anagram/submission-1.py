class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        sd = {}

        for c in s:
            sd[c] = sd.get(c, 0) + 1

        for c in t:
            sd[c] = sd.get(c,0) - 1
            if sd[c] < 0:
                return False

        return True