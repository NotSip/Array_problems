"Find Maximum Product Pair: Find two elements whose product is maximum."

from typing import List

nums = [3, 4, 5, 2]


def maxProduct(nums: List[int]) -> int:
    if len(nums) < 2:
        return 0

    first_max = second_max = float("-inf")

    for num in nums:
        if num > first_max:
            second_max = first_max
            first_max = num
        elif num > second_max:
            second_max = num

    return first_max * second_max


print(maxProduct(nums))
