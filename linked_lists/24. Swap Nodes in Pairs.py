# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head == None:
            return None 
        if head.next == None:
            return head
        #mistook adjacency at first 

        curr = head
        head = head.next
        prev = None
        while curr and curr.next:

            swi = curr.next
            curr.next = swi.next
            swi.next = curr
            if prev:
                prev.next = swi
            prev = curr
            curr = curr.next
            
        
        return head