"Find Majority Element: Find the element that appears more than n/2 times."

nums = [2, 2, 1, 1, 1, 2, 2]

hash_map = {}
n = len(nums)
for i in nums:
    if i not in hash_map:
        hash_map[i] = 1
    else:
        hash_map[i] += 1
for i, v in hash_map.items():
    if v > (n / 2):
        print(i)
