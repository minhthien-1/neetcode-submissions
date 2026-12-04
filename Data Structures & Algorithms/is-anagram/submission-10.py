class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        a = {}
        for i in range(len(s)):
            a[s[i]] = a.get(s[i], 0) + 1
        for j in range(len(t)):
            if a.get(t[j], 0) == 0:
                return False
            a[t[j]] = a.get(t[j], 0) - 1
        return True
