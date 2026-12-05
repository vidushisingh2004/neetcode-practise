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

        return a == b

# So I created 2 dictonaries and counted the freq of the chars in each list. Then compared the 2. Time complexity: O(n)  Space Complexity: O(k)
        

        


        