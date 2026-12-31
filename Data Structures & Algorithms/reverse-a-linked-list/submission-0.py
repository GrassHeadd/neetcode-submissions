# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # starter, get the next on a temp, curr point to prev, curr = temp
        temp_head = None

        while head != None:
            temp = head.next
            head.next = temp_head # point to previous one
            temp_head = head # update temp head to be current one
            head = temp # move head to next
        return temp_head
