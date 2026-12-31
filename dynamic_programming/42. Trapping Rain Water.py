class Solution:
    def trap(self, height: list[int]) -> int:
        l = 0
        r = len(height) 
        peak = height.index(max(height))
        water = 0
        i = l + 1
        while i< peak :
            if height[i] < height[i-1]:
                w = height[i -1]
                while height[i] < w:
                    water += height[i-1] - height[i]
                    height[i] = height[i-1]
            i += 1
        
        i = r -2
        while i>peak:

            if height[i] < height[i+1]:
                water += height[i+1] - height[i]
                height[i] = height[i+1] 
            i -= 1

        print(height)
        return water

            


