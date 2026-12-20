class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        #this was a O(n2) approach even if it passed we should make it optimal for now 

        """for i in range(n):
            mx = nums[i]
            mn = nums[i]
            for j in range(i , n):
                mx = max(nums[j],mx)
                mn = min(nums[j],mn)
                ans += (mx - mn)
            
        return ans"""
        stack = [0]
        for i in range(1,n):
            if nums[i] <= nums[stack[-1]]:
                while stack and nums[i] <= nums[stack[-1]]:
                    a = stack.pop()
                    if stack:
                        left = stack[-1]
                    else:
                        left = -1

                    ans +=  (nums[a]*(a-left)*(i-a))

            stack.append(i)
        
        while stack:
            a = stack.pop()
            left = stack[-1] if stack else -1
            ans += nums[a] * (a - left) * (n - a)

        stack = [0] 
        mn = ans
        ans  = 0

        for i in range(1,n):
            if nums[i] >= nums[stack[-1]]:
                while stack and nums[i] >= nums[stack[-1]]:
                    a = stack.pop()
                    if stack:
                        left = stack[-1]
                    else:
                        left = -1

                    ans +=  (nums[a]*(a-left)*(i-a))

            stack.append(i)
        
        while stack:
            a = stack.pop()
            left = stack[-1] if stack else -1
            ans += nums[a] * (a - left) * (n - a)    
        mx = ans

        return mx-mn








