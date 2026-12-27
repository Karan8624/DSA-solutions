# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        
        curr = head
        if curr == None:
            return None
        l = 0
        prev = None
        while curr:
            l+=1
            prev = curr
            curr = curr.next
        e2 = prev
        curr = head
        if k == l:
            return head
        elif k < l:
            for i in range(l-k-1):
                curr = curr.next
            e1 = curr

            e2.next = head
            head = e1.next
            e1.next = None

            return head
        else:
            k = k%l
            for i in range(l-k-1):
                curr = curr.next
            e1 = curr

            e2.next = head
            head = e1.next
            e1.next = None

            return head
