"Sort an Array of 0s, 1s, and 2s: Sort an array consisting of only 0s, 1s, and 2s."

nums = [2, 0, 2, 1, 1, 0]
l = 0
m = 0
n = len(nums)
h = n - 1
while m <= h:

    if nums[m] == 0:
        nums[l], nums[m] = nums[m], nums[l]
        l += 1
        m += 1
    elif nums[m] == 1:
        m += 1

    else:
        nums[m], nums[h] = nums[h], nums[m]
        h -= 1
