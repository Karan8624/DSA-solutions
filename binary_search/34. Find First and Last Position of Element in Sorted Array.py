class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        left = 0
        l = len(nums)
        if l > 1 and nums[0] == nums[-1] and nums[0] == target:
            return [0 ,  len(nums)-1]
        elif l == 0:
            return [-1,-1]
        elif l == 1:
            if nums[0] == target:
                return[0,0]
            else:
                return[-1,-1]
        right = l - 1

        while left <= right:
            mid  = (left + right)//2
            if nums[mid] == target:
                break
            elif target < nums[mid]:
                right  = mid -1
            else:
                left = mid + 1
        
        if nums[mid] != target:
            return [-1,-1]
        
        left = 0
        right  = mid - 1

        start = mid
        while left <= right:
            mid  = (left + right)//2
            if nums[mid] == target:
                start = mid
                right = mid-1
            elif target < nums[mid]:
                right  = mid -1
            else:
                left = mid + 1
        
        end = mid 
        left = mid+1
        right = l-1
        while left <= right:
            mid  = (left + right)//2
            if nums[mid] == target:
                end = mid
                left = mid+1
            elif target < nums[mid]:
                right  = mid -1
            else:
                left = mid + 1
    
        return [start , end]    