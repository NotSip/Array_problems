"Check if Array is Sorted"

nums = [77, 18, 20, 22, 85, 6, 48, 64, 75, 68]

check = float("-inf")

for i in nums:
    check = max(check, i)

if check == nums[-1]:
    print(True)
else:
    print(False)
