# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        mid, end = head, head
        while end and end.next:
            mid = mid.next
            end = end.next.next
        
        newhead, curr = None, mid.next
        mid.next = None

        while curr:
            temp = curr.next
            curr.next = newhead
            newhead = curr
            curr = temp
            
        while True:
            if not head or not newhead:
                return
            if head:
                a = head.next
                head.next = newhead
                head = a
            if newhead:
                b = newhead.next
                newhead.next = head
                newhead = b
        


        
