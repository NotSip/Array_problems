"Find the First Missing Positive: Find the smallest positive integer missing in the array."

nums = [3, 4, -1, 1]
n = len(nums)

for i in range(n):
    if nums[i] <= 0:
        nums[i] = n + 1

for i in range(n):
    num = abs(nums[i])
    if 1 <= num <= n:
        nums[num - 1] = -abs(nums[num - 1])

for i in range(n):
    if nums[i] > 0:
        print(i + 1)
        break
else:
    print(n + 1)
