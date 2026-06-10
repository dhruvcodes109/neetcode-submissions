class Solution:
    def maxArea(self, heights: List[int]) -> int:
        

        res = 0
        maximum_area = 0

        l, r = 0, len(heights) - 1
        while l < r:
            res = (r - l) * min(heights[r], heights[l])
            maximum_area = max(maximum_area, res)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

            
        return maximum_area
            