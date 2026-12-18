class Solution:
    def reverseWords(self, s: str) -> str:
        l = s.split()
        ans = ""
        n = len(l)
        for i in range( 0 ,n -1):
            ans = ans + l[n-1-i] + " "

        return ans + l[0]

