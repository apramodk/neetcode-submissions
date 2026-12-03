class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # given 2 strings, s and t,
        # figure out if s and t are anagrams

        # is an anagram when two string contain the same characters at equal frequencies
        
        # all input will only contain lowercase alphabetic chars
        return sorted(s) == sorted(t)        