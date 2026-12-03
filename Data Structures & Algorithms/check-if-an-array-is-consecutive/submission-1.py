class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        # given a list of ints, nums
        # figure out if all numbers from the smallest value,x, to x+(n-1) is in the array
        nums.sort()
        x = nums[0]
        for i,num in enumerate(nums):
            if num != x+i:
                return False

        return True
            
