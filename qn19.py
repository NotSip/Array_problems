"Find Subarray with Given Sum."

nums = [1, 1, 1]
k = 2

prefix_map = {0: 1}
prefix_sum = 0
count = 0

for num in nums:
    prefix_sum += num
    complement = prefix_sum - k

    if complement in prefix_map:
        count += prefix_map[complement]

    prefix_map[prefix_sum] = prefix_map.get(prefix_sum, 0) + 1

print(count)
