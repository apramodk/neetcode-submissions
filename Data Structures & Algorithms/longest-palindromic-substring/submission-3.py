class Solution:
    def longestPalindrome(self, s: str) -> str:
        # ababd
        maxPalindrome = ""
        for i in range(len(s)):
            for j in range(i, len(s)):
                if s[i] != s[j]:
                    continue
                # print(s[i:j])
                if self.isPalindrome(s[i:j+1]):
                    maxPalindrome = s[i:j+1] if len(s[i:j+1]) > len(maxPalindrome) else maxPalindrome

        return maxPalindrome

    def isPalindrome(self, s: str) -> bool:
        return s == s[::-1]