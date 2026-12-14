from sortedcontainers import SortedSet

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) < 1:
            return 0

        ss = SortedSet(nums)

        maxSeq = 1
        seq = 1
        for i in range(1,len(ss)):
            if ss[i-1]+1 == ss[i]:
                seq += 1
                maxSeq = max(seq, maxSeq)
            else:
                seq = 1
        
        return maxSeq