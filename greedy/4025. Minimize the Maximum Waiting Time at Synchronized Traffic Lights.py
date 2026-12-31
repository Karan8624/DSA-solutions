class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        lights = sorted(lights)
        most  = lights[-1]
        wait = 0
        for n in arrivalTime:
            r = (n%period )
            if r >= most:
                wait = max(wait , period - r )
        
        return wait

