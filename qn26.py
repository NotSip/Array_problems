"Find Peak Element: A peak element is greater than its neighbors. Find one such element."

nums = [1, 2, 1, 3, 5, 6, 4]


def find_peak_binary(nums):
    left, right = 0, len(nums) - 1

    while left < right:
        mid = (left + right) // 2

        if nums[mid] < nums[mid + 1]:
            left = mid + 1
        else:
            right = mid

    return left


nums = [1, 3, 5, 4, 2]
print(find_peak_binary(nums))
