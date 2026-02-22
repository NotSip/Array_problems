"Rotate Array by k Positions: Rotate the array to the right by k positions"

from typing import List

nums = [77, 18, 20, 22, 85, 6, 48, 64, 75, 68]
k = 3
n = len(nums)


def reverse(nums: list, l: int, r: int):
    while l < r:
        nums[l], nums[r] = nums[r], nums[l]
        l += 1
        r -= 1


reverse(nums, n - k, n - 1)
reverse(nums, 0, n - k - 1)
reverse(nums, 0, n - 1)

print(nums)
