class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        
        diff  = [0]*n
        left = [2]*n
        left[0] = 1
        right = [2]*n
        right[-1] = 1


        for i in range(1,n):
            diff[i] = nums[i] - nums[i-1]
            if i >= 2:
                if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                    left[i] = left[i-1] + 1
                if nums[n-i] - nums[n-1-i] == nums[n-i+1] - nums[n-i]:
                    right[n-1-i] = right[n-i] + 1

        best = max(left)

        for i in range(n):
            if i==0:
                if nums[1] - nums[0] != nums[2] -nums[1]:
                    best = max(right[1] + 1 , best)
            elif i == n-1:
                if nums[i-1] -nums[i-2] != nums[i] - nums[i-1]:
                    best =  max(left[i-1]+1 , best)
            else:
                best  = max(left[i-1]+1 ,right[i+1]+1,best )
                temp = (nums[i+1] - nums[i-1])
                if temp%2 == 0:
                    d = temp//2
                    l = 1
                    r =1
                    if i>=2 and nums[i-1] -nums[i-2] == d:
                        l = left[i-1]
                    if i<=n-3 and nums[i+2] - nums[i+1] == d:
                        r = right[i+1]

                    best = max(l+r+1 ,best )


        return best

    