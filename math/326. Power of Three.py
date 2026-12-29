class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n == 0:
            return False
        if n == 1:
            return True
        c = 3

        while n != c:
            if n %c != 0:
                return False
            else:
                c = c *3
        
        return True