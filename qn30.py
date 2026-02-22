"Product of Array Except Self"

nums = [1, 2, 3, 4]

"Output: [24,12,8,6]"
n = len(nums)

left = [1] * n
for i in range(1, n):
    left[i] = left[i - 1] * nums[i - 1]

right = [1] * n
for i in range(n - 2, -1, -1):
    right[i] = right[i + 1] * nums[i + 1]

result = [left[i] * right[i] for i in range(n)]
print(result)
