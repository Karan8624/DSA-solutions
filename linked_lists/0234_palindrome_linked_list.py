# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


#The first one worst on both complexities

class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        curr  = head
        num = ""
        while curr:
            num += str(curr.val)
            curr = curr.next

        return num == num[::-1]

#The second one a bit better on space but even worse on time 
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        curr  = head
        num1 = ""
        num2 = ""
        if not curr.next:
            return True
        slow = curr
        fast  = curr
        l1 = 0
        l2 = 0
        while fast and fast.next:
            num1 += str(slow.val)
            l1 += 1
            slow =  slow.next
            fast = fast.next.next
        while slow:
            num2 += str(slow.val)
            l2 += 1
            slow = slow.next
        if l1 == l2:
            return num1 == num2[::-1]
        else:
            return num1 == num2[l2-1:0:-1]

#last one a lot better on both time and space

class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        #better on the space part but still worse on time 
        curr  = head

        if not curr.next:
            return True
        slow = curr
        fast  = curr
    
        while fast and fast.next:
            slow =  slow.next
            fast = fast.next.next

        curr = slow
        prev = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        n1 = head
        n2 = prev

        while n2:
            if n1.val != n2.val:
                return False
            n1 = n1.next
            n2 = n2.next
        
        return True
