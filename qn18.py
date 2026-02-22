"Move Zeroes to End: Move all zeroes in an array to the end while maintaining the order of non-zero elements."

nums = [4, 2, 4, 0, 0, 3, 0, 5, 1, 0]

l = 0
for r in range(len(nums)):
    if nums[r] != 0:
        nums[l], nums[r] = nums[r], nums[l]
        l += 1

print(nums)
