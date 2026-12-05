class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # go through the list and sort every word first

        # go through the list again a second time in a different loop, and then check if the current one and the next one is the same, if so put them together, and contin8iue as you find other anagrams, if no anagrams, skip the pointer 
        ans = defaultdict(list)
        for word in strs: 
            key = "".join(sorted(word))
            ans[key].append(word)
        
        return list(ans.values())