# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def middleNode(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        slow = head
        fast = head

        # fast идёт по 2 шага, slow по 1
        # когда fast дойдёт до конца slow будет только в середине
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        return slow
    
# Проверил на leetcode, все тесты прошло https://leetcode.com/problems/middle-of-the-linked-list/submissions/1939142910