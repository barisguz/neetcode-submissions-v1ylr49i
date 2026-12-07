class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        resMap = defaultdict(list)

        for num in strs: 
            numSorted = "".join(sorted(num))
            resMap[numSorted].append(num)
        
        return list(resMap.values())