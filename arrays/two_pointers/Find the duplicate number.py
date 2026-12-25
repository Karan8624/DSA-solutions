#best time complexity but bad space complexity
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        prev  = set()

        for n in nums:
            if n not in prev:
                prev.add(n)
            else:
                return n

#better space but bad time 
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
            
        ans = -1
        n = len(nums)
        nums= sorted(nums)
        prev = -1
        for n in nums:
            if n == prev:
                return n
            else:
                prev= n

#the optimized midway for both

class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        
        slow = nums[0]
        fast = nums[nums[0]]

        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]
        
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow
        

    
        