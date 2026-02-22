"Rearrange Array Alternately: Rearrange an array such that elements alternate between the largest and smallest."

from typing import List


def wiggleSort(nums: List[int]) -> None:
    n = len(nums)
    sorted_nums = sorted(nums)

    mid = (n - 1) // 2
    small = sorted_nums[: mid + 1]
    large = sorted_nums[mid + 1 :]

    result = [0] * n
    small.reverse()
    large.reverse()

    small_idx, large_idx = 0, 0
    for i in range(n):
        if i % 2 == 0:
            result[i] = small[small_idx]
            small_idx += 1
        else:
            result[i] = large[large_idx]
            large_idx += 1

    for i in range(n):
        nums[i] = result[i]


nums = [1, 5, 1, 1, 6, 4]
wiggleSort(nums)
print(nums)
