#Definition for singly-linked list.
class ListNode:
        def __init__(self, val=0, next=None):
            self.val = val
            self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        curr = head
        small = ListNode(0)
        big = ListNode(0)
        small_end =  small
        big_end = big

        while curr:
            if curr.val < x:
                small_end.next = curr
                small_end = small_end.next
            else:
                big_end.next = curr
                big_end = big_end.next
            curr = curr.next
        big_end.next  = None
        small_end.next = big.next

        return small.next

