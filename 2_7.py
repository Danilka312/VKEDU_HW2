class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0

        slow = 0  # позиция последнего уникального элемента

        # fast пробегает весь массив
        for fast in range(1, len(nums)):
            if nums[fast] != nums[slow]:
                slow += 1
                nums[slow] = nums[fast]  # перезаписываем, то есть кладём новый уникальный элемент вперёд

        return slow + 1

# Проверил на leetcode, все тесты прошло https://leetcode.com/problems/remove-duplicates-from-sorted-array/submissions/1939159214