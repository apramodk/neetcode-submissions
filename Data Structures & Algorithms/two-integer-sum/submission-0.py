class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sd = {}

        for i,n in enumerate(nums):
            ctar = target - n

            if ctar in sd:
                return [sd[ctar], i]
            sd[n] = i

        return []