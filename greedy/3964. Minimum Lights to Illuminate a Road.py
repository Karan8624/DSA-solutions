class Solution:
    def minLights(self, lights: list[int]) -> int:
        l = len(lights)
        rem = []
        power = 0
        temp = 0
        for i in range(l):
            if lights[i] != 0:
                while rem and i - rem[-1] <= lights[i]:
                    lights[rem.pop()] = 1
                    temp -= 1
                power = max(power -1  , lights[i])
            else:
                if power > 0:
                    lights[i] = 1
                    power-=1
                else:
                    rem.append(i)
        ans, i = 0, 0
        r = len(rem)
        while i < r:
            d = rem[i]
            ans += 1
            while i < r and rem[i] <= d + 2:
                i += 1
        return ans
                

                


