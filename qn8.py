"Find Pair with Given Sum: Find a pair of elements that adds up to a target sum"

nums = [77, 18, 20, 22, 85, 6, 48, 64, 75, 68]
target = 95


def Twosum(nums, target):
    n = len(nums)
    seen = {}

    for i in range(n):
        remaining = target - nums[i]
        if remaining in seen:
            print(seen[remaining], i)
        else:
            seen[nums[i]] = i


Twosum(nums, target)
