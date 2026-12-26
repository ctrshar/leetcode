class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        prev = dummy

        while prev.next and prev.next.next:
            c1 = prev.next
            c2 = c1.next

            prev.next = c2
            c1.next = c2.next
            c2.next = c1

            prev = c1

        return dummy.next
