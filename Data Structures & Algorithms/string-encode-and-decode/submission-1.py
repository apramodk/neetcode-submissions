class Solution:

    def encode(self, strs: List[str]) -> str:
        md = ""
        for string in strs:
            md += f"{len(string)}#{string}"
        print(md)
        return md

    def decode(self, s: str) -> List[str]:
        i = 0
        num = ""
        ret = []
        while i < len(s):
            if s[i] == "#":
                inum = i+int(num)+1
                ret.append(s[i+1:inum])
                i = inum
                num = ""
                continue
            
            num += s[i]
            i += 1

        return ret