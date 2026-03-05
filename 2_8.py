# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        temp = ListNode(0)
        tail = temp

        a, b = list1, list2

        # пока оба списка не закончились цепляем меньший узел
        while a is not None and b is not None:
            if a.val <= b.val:
                tail.next = a      # цепляем узел из a
                a = a.next         # двигаем a
            else:
                tail.next = b      # цепляем узел из b
                b = b.next         # двигаем b

            tail = tail.next       # и хвост всегда двигаем вперёд

        # один из списков мог остаться, значит просто прицепляем остаток
        tail.next = a if a is not None else b

        return temp.next
    
    # Проверил на leetcode, все тесты прошло https://leetcode.com/problems/merge-two-sorted-lists/submissions/1939160773