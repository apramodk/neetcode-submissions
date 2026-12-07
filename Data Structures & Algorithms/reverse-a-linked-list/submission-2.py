# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None or head.next == None:
            return head

        parent = head
        child = head.next
        parent.next = None

        while True:
            tmp = child.next
            child.next = parent
            parent = child
            if tmp == None:
                break
            child = tmp

        return child