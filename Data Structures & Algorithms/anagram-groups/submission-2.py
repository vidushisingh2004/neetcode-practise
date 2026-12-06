class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for char in strs:
            key = "".join(sorted(char))
            d[key] = d.get(key,[]) 
            d[key].append(char)
        return list(d.values())


# learn the better solution
        