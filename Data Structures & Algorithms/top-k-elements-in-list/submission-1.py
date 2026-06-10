class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = dict()

        for i in nums:
            hashmap[i] = 1 + hashmap.get(i, 0)
        
        res = []
        
        for j in range(k):
            maxrep = max(hashmap, key = hashmap.get)
            
            res.append(maxrep)
            hashmap.pop(maxrep)
        return res


