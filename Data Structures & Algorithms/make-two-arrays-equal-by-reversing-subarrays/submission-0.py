class Solution:
    def canBeEqual(self, target: List[int], arr: List[int]) -> bool:
        pass

        ## if two sets are not equal, return false 

        return sorted(target) == sorted(arr)