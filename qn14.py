"Find Intersection of Two Arrays: Find the common elements between two arrays"

nums1 = [4, 3, 2, 3, 1]
nums2 = [2, 2, 5, 2, 3, 6]

count_1 = 0
count_2 = 0
n = len(nums1)
m = len(nums2)
hash_map = set(nums1)
hash_map_ = set(nums2)
for i in nums1:
    if i in hash_map_:
        count_1 += 1

for j in nums2:
    if j in hash_map:
        count_2 += 1

print(count_1, count_2)
