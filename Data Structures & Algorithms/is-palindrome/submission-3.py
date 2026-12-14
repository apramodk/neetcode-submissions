class Solution:
    def isPalindrome(self, s: str) -> bool:
        # s.lower()
        valid = set(list("abcdefghijklmnopqrstuvwxyz1234567890"))
        l,r = 0, len(s)-1
        
        s = s.lower()
        ls = list(s)

        for i in range(len(ls)):
            if not ls[i] in valid:
                ls[i] = ""
        cmps = "".join(ls)

        return cmps == cmps[::-1]