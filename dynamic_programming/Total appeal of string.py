class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        l = set(nums2)
        c  = set()
        ans = []
        for n in nums1:
            if n in l and n not in c :
                ans.append(n)
                c.add(n)
        return ans 
 