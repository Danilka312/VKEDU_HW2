# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        prev = None
        cur = head

        # идем по списку 1 раз и на каждом шаге разворачиваем одну стрелку
        while cur is not None:
            nxt = cur.next      # сохраняем хвост иначе потеряем оставшуюся часть
            cur.next = prev     # разворячиваем ссылку cur -> prev
            prev = cur          # prev теперь указывает на новую голову
            cur = nxt           # переходим к следующему узлу изначального списка

        return prev
    

# Проверил на leetcode, все тесты прошло https://leetcode.com/problems/reverse-linked-list/submissions/1939141479