# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """



        """ 
       The common approach
       dummy = head
        curr = head
        count = 0
        while curr:
            count += 1
            curr = curr.next
        middle = (count)//2
        for i in range(middle):
            head  = head.next
        return head"""

        fast  =head
        slow = head
        while fast and fast.next:
            slow  = slow.next
            fast = fast.next.next
        
        return slow