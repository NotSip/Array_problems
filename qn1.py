"Reverse an Array"

nums = [3, 4, 5, 6, 4, 3, 2]
n = len(nums)
l = 0
r = n - 1

while l < r:
    nums[l], nums[r] = nums[r], nums[l]
    l += 1
    r -= 1

print(nums)
