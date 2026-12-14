class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        maxArea = 0

        while l < r:
            lval, rval = heights[l], heights[r]
            maxArea = max(maxArea, ((r-l) * min(lval, rval)))

            if lval < rval:
                l += 1
            else:
                r -=1
        
        return maxArea