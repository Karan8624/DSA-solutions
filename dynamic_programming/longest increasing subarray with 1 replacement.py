class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        left = [1]*n
        right = [1]*n

        for i in range(1,n):
            if nums[i] >= nums[i-1]:
                left[i] += left[i-1]
                
            if nums[n-1-i] <= nums[n-i]:
                 right[n-1-i] += right[n-i]

        best = max(left)
        for i in range(n):
            if i==0:
                if nums[i] > nums[i+1]:
                    best = max(right[i+1]+1 , best)
            elif i == n-1:
                if nums[i-1] >nums[i]:
                    best = max(left[i-1] +1 , best)
            else:
                if nums[i-1] <= nums[i+1]:
                    best = max(left[i-1] + right[i+1] + 1 , best)
                else:
                    best =  max(left[i-1] +1, best, right[i+1] +1)

            
            


        return best




