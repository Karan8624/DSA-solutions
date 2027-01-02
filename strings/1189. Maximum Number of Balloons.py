class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        if len(text) < 7:
            return 0
        b = "balloon"
        check = {}
        for c in set(b):
            check[c] = 0
        
        for c in text:
            if c in check:
                check[c] += 1

        for c in "lo":
            check[c] = check[c]//2 
        return min(check.values())