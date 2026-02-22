"Remove Duplicates from Array: Remove duplicates from the array while maintaining order"

nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]

my_list = []
for i in nums:
    if i not in my_list:
        my_list.append(i)

print(my_list)
