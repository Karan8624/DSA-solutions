class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        rec1 = {}
        rec2 = {}
        pat = list(pattern)
        s = s.split()
        if len(pat) != len(s):
            return False
    
        for i in range(len(s)):
            if pat[i] not in rec1 and s[i] not in rec2:
                rec1[pat[i]] = s[i]
                rec2[s[i]] = pat[i]           
            if rec1.get(pat[i]) == s[i] and rec2.get(s[i]) == pat[i]:
                continue
            else:
                return False
        return True