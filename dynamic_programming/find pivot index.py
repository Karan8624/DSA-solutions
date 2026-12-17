class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n = len(nums)
        if n==1:
            return 0
        
        left = list(nums)
        right = list(nums)



        for i in range(1,n):
            left[i] += left[i-1]
            right[n-i-1] += right[n-i]
        
        for i in range(n):
            if left[i] == right[i]:
                return i
        print(left)
        print(right)
        return -1

        
