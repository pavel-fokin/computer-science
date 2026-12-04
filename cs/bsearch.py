# pylint:disable=invalid-name
import operator


def bsearch(nums, target, reverse=False):
    """Binary search on sorted arrays

    reverse=False, ascending order
    reverse=True, descending order
    """
    cmp = operator.gt if reverse else operator.lt

    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        if cmp(nums[mid], target):
            left = mid + 1
        else:
            right = mid - 1

    return -1
