class Solution:
    def maxArea(self, height: list[int]) -> int:
        """        left  = height[:]
        right = height[:]
        l = len(height)
        for i in range(len(height)):
            left[i] *= i+1
            right[1-i-1] *= i+1
        
        w1= left.index(max(left))
        w2 = right.index(max(right))
        print(w1,w2)
        if height[w1] != height[w2]:
            return abs(min(height[w1], height[w2])*(w2-w1))
        else:
            if w1 == w2:
                return height[w1] ** 2
        
        
        """
        # the above attempt failed

        l = 0
        r = len(height) - 1
        ans = 0
        while l<r:
            temp = min(height[l], height[r])*(r - l)
            ans = max(ans , temp)
            if height[l] < height[r]:
                l += 1
            else:
                r-=1
        
        return ans

            