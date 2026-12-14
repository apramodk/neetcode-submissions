class Solution:
    def countSubstrings(self, s: str) -> int:
        numSS = 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                numSS += self.isPalindrome(s[i:j+1])
        return numSS

    def isPalindrome(self, s: str) -> bool:
        return s == s[::-1]