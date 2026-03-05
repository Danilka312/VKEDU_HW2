class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        i = 0  # указатель по s

        # i - по s = медленный
        # j - по t = быстрый


        # j бежит по t, i двигаем только когда нашли совпадение
        for ch in t:
            if i < len(s) and s[i] == ch:
                i += 1

        # если все символы s встретились в t по порядку = True
        return i == len(s)



# class Solution(object):
#     def isSubsequence(self, s, t):
#         """
#         :type s: str
#         :type t: str
#         :rtype: bool
#         """
#         q = list(s)   # очередь символов
#         head = 0      # указатель на текущую голову очереди

#         for ch in t:
#             if head < len(q) and q[head] == ch:
#                 head += 1  # pop головы, но за O(1)

#         return head == len(q)
   

# Проверил на leetcode, все тесты прошло https://leetcode.com/problems/is-subsequence/submissions/1939164084
# Вот другая реализация https://leetcode.com/problems/is-subsequence/submissions/1939151655