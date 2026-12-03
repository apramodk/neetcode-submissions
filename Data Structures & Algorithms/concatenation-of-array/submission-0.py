class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # given an arr of ints, nums, containing n elements
        # return an arr of ints, ans, containing 2n elements
            # such that
            # ans[i] == nums[i]
            # ans[i+n] = nums[i]
        
        return nums+nums