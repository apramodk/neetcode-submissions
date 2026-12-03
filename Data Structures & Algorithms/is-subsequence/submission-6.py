class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # given two strings, containing only lowercase letters
        # return whether s is a subsequence of t, such that, each element in s appears in t in order
        si = 0
        for i in range(len(t)):
            if si >= len(s):
                break
            if t[i] == s[si]:
                si += 1

        return si == len(s)