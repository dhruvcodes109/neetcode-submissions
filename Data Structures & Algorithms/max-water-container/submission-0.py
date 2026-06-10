class Solution:
    def maxArea(self, heights: List[int]) -> int:
        hashmap = {}
        for i, val in enumerate(heights):
            hashmap[i] = val

        res = 0
        maximum_area = 0

        l, r = 0, len(hashmap) - 1
        while l < r:
            res = (r - l) * min(hashmap[r], hashmap[l])
            maximum_area = max(maximum_area, res)
            if hashmap[l] <= hashmap[r]:
                l += 1
            else:
                r -= 1

            
        return maximum_area
            