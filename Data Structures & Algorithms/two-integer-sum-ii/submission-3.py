class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        l,r = 0, len(numbers)-1

        while l < r:
            cSum = numbers[l] + numbers[r]
            if cSum == target:
                break

            if cSum > target:
                r -= 1
            else:
                l += 1

        return [l+1,r+1]