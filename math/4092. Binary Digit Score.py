class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        c = a
        d = b
        s1 = 0
        s2 = 0
        while c >=1:
            if c %2  == 1:
                s1 += 1
            c = c //2

        while d >= 1:
            if d%2 == 1:
                s2 += 1
            d = d//2

        if s1 >= s2:
            return int(s1*s2)
        else:
            return int(s2/s1)