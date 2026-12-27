    # Definition for singly-linked list.
    # class ListNode:
    #     def __init__(self, val=0, next=None):
    #         self.val = val
    #         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        curr = head
        dummy = ListNode(0, head)

        if not curr.next:
            return head
        bef = dummy
        for i in range(left - 1):
            bef = bef.next
        curr = bef.next
        
        prev = None

        n = right - left 
        for i in range(n+1):
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        bef.next.next = curr
        bef.next = prev

        return dummy.next

