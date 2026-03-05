# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def removeElements(self, head, val):
        """
        :type head: Optional[ListNode]
        :type val: int
        :rtype: Optional[ListNode]
        """
        dummy = ListNode(0, head)  # фиктивная голова чтобы можно было удалять и первый узел тоже
        prev = dummy
        cur = head

        # идём по списку и вырезаем узлы со значением val
        while cur is not None:
            if cur.val == val:
                prev.next = cur.next   # удаление cur и prev перепрыгивает через cur
                cur = cur.next         # двигаем cur дальше, prev не двигаем, то есть он всё ещё перед новым cur
            else:
                prev = cur             # если не удаляем, оба шагают вперёд
                cur = cur.next

        return dummy.next
    
# Проверил на leetcode, все тесты прошло https://leetcode.com/problems/remove-linked-list-elements/submissions/1939145442