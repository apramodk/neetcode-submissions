class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # to visualize we basically wanna do prod(nums) = pd, and each element i in ret will contains pd/nums[i]

        # but we cant use division operator, so really what we want is a running multiple
        sz = len(nums)
        lft = [[1,1] for _ in range(sz)]

        lprd = 1
        rprd = 1
        for i in range(sz):
            r = (sz-1) - i

            lft[i][0] = lprd
            lprd *= nums[i]

            lft[r][1] = rprd
            rprd *= nums[r]


        return [lval*rval for lval,rval in lft]