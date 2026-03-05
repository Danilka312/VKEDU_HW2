# Видимо "залетная" задача с 1 семинара))

class Solution(object):
    def hasPairWithSum(self, nums, target):
        i, j = 0, len(nums) - 1

        while i < j:
            s = nums[i] + nums[j]
            if s == target:
                return True
            if s < target:
                i += 1   # сумма маленькая значит увеличиваем левый, чтобы сумма росла
            else:
                j -= 1   # сумма большая значит уменьшаем правый, чтобы сумма падала

        return False


# def check(nums, target, exp):
#     got = Solution().hasPairWithSum(nums, target)
#     assert got == exp, (nums, target, got, exp)

# check([1, 2, 3, 4, 6], 6, True)        # 2+4
# check([1, 2, 3, 4, 6], 11, False)
# check([], 5, False)
# check([5], 5, False)
# check([1, 1, 1, 1], 2, True)
# check([-5, -2, 0, 1, 3, 10], 8, True)  # -2 + 10
# check([-5, -2, 0, 1, 3, 10], 7, False) # нет пары на 7
# print("OK")