class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        emp_for0 = [0] * len(nums)
        has = {}
        count = {}
        prod = 1
        res = []
        for index, value in enumerate(nums):
            has[index] = value
        for i, n in enumerate(nums):
            count[n] = count.get(n, 0 ) + 1
            if n == 0 and count[n] == 2:
                return emp_for0
            val = has.pop(i)
            prod = 1
            for value in has.values():
                prod *= value
            res.append(prod)
            has[i] = val
        return res