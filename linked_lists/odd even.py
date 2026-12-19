# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        odd_head = ListNode(0)
        even_head = ListNode(0)
        curr = head
        odd = odd_head
        even  = even_head
        flag = 0
        while curr:
            if flag == 0:
                odd.next = curr
                odd = odd.next
                flag = 1
            else:
                even.next = curr
                even = even.next
                flag = 0
            curr = curr.next
        
        even.next = None
        odd.next = even_head.next
        return odd_head.next

