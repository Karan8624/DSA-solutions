class Solution:
    def flipLights(self, n: int, pre: int) -> int:
        if pre == 0:
            return 1
        
        if n>=3:
            n = 3
        
        if n == 1:
            return n + 1
        
        if n == 2:
            if pre == 1:
                return n+1
            else:
                return  n+2

        if pre == 1:
            return n+1
        if pre == 2:
            return n+ pre +2
        
        return 8
            
        
        