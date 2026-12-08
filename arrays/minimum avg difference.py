class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        fow = [0]*(n+1)
        back = [0]*(n+1)
        for i in range(0,n):
            fow[i] = fow[i-1] + nums[i]
            back[n-1-i] = back[n-i] + nums[n-1-i]
        res = [0]*n
        mini = float('inf')
        best = 0
        for k in range(n):
            r = n-k-1
            if r !=  0:
                res[k] = abs((fow[k]//(k+1)) - (back[k+1]//r))
            else:
                res[k] = fow[k]//(k+1)

            mini = min(res[k] , mini)
            if mini != res[best]:
                best = k



        return best