"Find Duplicates in an Array"

arr = [4, 3, 2, 7, 8, 2, 3, 1]

hashmap = {}
duplicates = []

for num in arr:
    if num in hashmap:
        hashmap[num] += 1
    else:
        hashmap[num] = 1

for num, count in hashmap.items():
    if count > 1:
        duplicates.append(num)


print(duplicates)
