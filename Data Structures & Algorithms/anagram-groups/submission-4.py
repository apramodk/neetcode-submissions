class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = dict()
        
        for string in strs:
            sortedString = "".join(sorted(string))
            # print(sortedString)
            seen.setdefault(sortedString, []).append(string)

        ret = []
        for _,v in seen.items():
            ret.append(v)

        return ret 