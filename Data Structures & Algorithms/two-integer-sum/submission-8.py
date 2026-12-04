class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ## go through the array, store the difference of each element between the target and them in a hashmap,
        ## check if the difference exists in the hashmap, if it doesreturn [hashmapkey, current Index]
        difMap = {}
        for i,num in enumerate(nums):
            diff = target - num

            if num in difMap:
                return [difMap[num],i]
             
            difMap[diff] = i