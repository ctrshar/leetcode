class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        ha = headA
        hb = headB
        while ha is not hb:
            ha = ha.next if ha else headA
            hb = hb.next if hb else headB
        return ha
