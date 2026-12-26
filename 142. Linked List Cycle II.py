# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return None

        fast, slow = head, head            
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if fast is slow:
                break
        if fast is None or fast.next is None:
            return None

        one, two = head, slow
        pos = 0
        while one is not two:
            one = one.next
            two = two.next
            pos += 1
        return one
