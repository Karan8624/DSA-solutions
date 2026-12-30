class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        from collections import Counter


        count  = Counter(arr)
        for c in arr:
            if count[c] == 1:
                k -= 1
                if  k == 0:
                    return c
            
        return ""