# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        val = l1.val + l2.val
        carry = val // 10
        ptr = ListNode(val % 10)
        ret = ptr
        l1,l2 = l1.next, l2.next

        """
            l1, l2, carry
            true, true, true    => add all
            true, true, false   => add all
            true, false, true   => (set l2 to 0, do not increment l2) add all 
            true, false, false  => (set l2 to 0, do not increment l2) add all
            false, true, true   => (set l1 to 0, do not increment l1) add all
            false, true, false  => (set l1 to 0, do not increment l1) add all
            false, false, true  => create new tailnode to carry
            false, false, false => exit
        """

        while l1 or l2 or carry > 0:
            v1, v2 = 0,0
            if l1:
                v1 = l1.val
                l1 = l1.next
            if l2:
                v2 = l2.val
                l2 = l2.next
                
            val = v1 + v2 + carry
            carry = val // 10
            val = val % 10

            ptr.next = ListNode(val)
            ptr = ptr.next
        
        return ret





