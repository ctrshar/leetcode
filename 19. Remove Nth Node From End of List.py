# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = fast = head
        curr = dummy
        for i in range (n):
            fast = fast.next
        while fast:
            curr = curr.next
            fast = fast.next
        curr.next = curr.next.next
        return dummy.next
            

        
        

        
