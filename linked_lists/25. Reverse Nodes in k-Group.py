# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        l = 0
        dummy = ListNode(0,head)
        bef = dummy
        curr = head
        while curr:
            l += 1
            curr = curr.next

        def rev(node ,  k):
            prev = None 
            curr = bef.next
            for i in range(k):
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            bef.next.next = curr
            bef.next = prev
        for i in range(l//k):
            end = bef.next
            rev(bef,k)
            bef = end

        return dummy.next
