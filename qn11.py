"Remove given Element from Array"

nums = [0, 1, 2, 2, 3, 0, 4, 2]
val = 2
n = len(nums)
l = 0
r = n - 1
while l < r:
    if nums[r] == val:
        r -= 1
    elif nums[l] == val:
        nums[l], nums[r] = nums[r], nums[l]
        l += 1
    elif nums[l] != val:
        l += 1
k = 0
for i in nums:
    if i != val:
        k += 1

print(nums, k)
