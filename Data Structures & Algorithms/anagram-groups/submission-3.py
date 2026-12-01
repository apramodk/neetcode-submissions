class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anp = {}
        bk = [0]*26
        ret = []

        # iter strings
        for s in strs:
            ck = bk.copy()
            # iter char
            for c in s:
                ck[ord(c)-ord('a')] += 1
            k = tuple(ck)
            if k not in anp:
                anp[k] = []
            anp[k].append(s)

        for k, v in anp.items():
            ret.append(v)
        
        return ret