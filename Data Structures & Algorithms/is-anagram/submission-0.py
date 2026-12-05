class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        a = {}
        b = {}
        for i in s:
            a[i] = a.get(i,0) + 1

        for c in t:
            b[c] = b.get(c,0) + 1

        if a == b:
            return True
        else:
            return False
        
        

        


        