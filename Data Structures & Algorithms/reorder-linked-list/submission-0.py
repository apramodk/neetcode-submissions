# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        nodeArr = []

        while head:
            nodeArr.append(head)
            head = head.next
            
        head = nodeArr[0]

        l,r = 1, len(nodeArr)-1
        doRight = True
        while l <= r:
            if  doRight:
                head.next = nodeArr[r]
                r -= 1
                doRight = False
            else:
                head.next = nodeArr[l]
                l += 1
                doRight = True

            head = head.next
        head.next = None