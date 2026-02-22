"Find the Missing Number: Find the missing number in an array of size n containing numbers from 1 to n."

nums = [3, 0, 1]
n = len(nums)
my_hashmap = {key: 0 for key in range(n + 1)}
for i in nums:
    if i not in my_hashmap:
        my_hashmap[i] = 1
    else:
        my_hashmap[i] += 1

for i, j in my_hashmap.items():
    if j == 0:
        print(i)
