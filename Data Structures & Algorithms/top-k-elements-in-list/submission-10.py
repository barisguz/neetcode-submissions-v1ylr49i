class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        numsMap = Counter(nums)
        res = []

        for key,v in sorted(numsMap.items(), key = lambda kv: kv[1], reverse = True):

            if k != 0: 
                res.append(key)
                k -= 1
            elif k == 0:
                return res
        return res