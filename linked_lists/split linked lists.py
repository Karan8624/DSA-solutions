# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def splitListToParts(self, head: ListNode | None, k: int) -> list[ListNode | None]:
        curr = head
        l = 0
        while curr:
            l += 1
            curr = curr.next
        equal = l//k
        extra = l%k 
        curr = head
        res = []
        for i in range(k):
            if i < extra:
                size  = equal + 1
            else:
                size = equal
            res.append(curr)
            for k in range(size  - 1):
                curr = curr.next
            
            if curr:
                temp = curr.next
                curr.next = None
                curr = temp
        return res

