class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        import heapq
        heap = [] 
        for c in s:
            if c not in d:
                d[c] = 1
            else:
                d[c] += 1

        top = sorted(d.values() , reverse = True)
        print(top)
        ans = 0

        for i in range(k,len(top) ):
            ans += top[i]

        return ans 
        

        
            
            


