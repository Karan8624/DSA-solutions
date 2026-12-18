class Solution:
    def isHappy(self, n: int) -> bool:
        done = set()
        num = n
        def summing(number):
            ans = 0
            while number>0:
                ans += (number%10)**2
                number = number//10

            return ans
        sumi = 0
        while sumi != 1:
            sumi  = summing(num)
            if sumi in done:
                return False
            num  = sumi
            done.add(sumi)
        return True




