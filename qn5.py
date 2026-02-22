"Count Frequency of Elements"

nums = [77, 18, 20, 22, 85, 6, 48, 64, 75, 68]

freq_map = {}

for i in nums:
    if i not in freq_map:
        freq_map[i] = 1
    else:
        freq_map[i] += 1

print(freq_map)
