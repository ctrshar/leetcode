class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = current = ListNode(0)
        carry = 0

        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            carry, digit = divmod(x + y + carry, 10)

            current.next = ListNode(digit)
            current = current.next

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next
