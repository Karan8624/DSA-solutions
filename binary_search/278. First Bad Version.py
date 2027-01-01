# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:

    def firstBadVersion(self, n: int) -> int:
        def isBadVersion():
            print("")
            return True
        l = 0
        r = n
        while 1:
            mid = (l + r)//2
            if isBadVersion(mid):
                if isBadVersion(mid-1):
                    r = mid-1
                else:
                    return mid
            else:
                l = mid+1
        

        