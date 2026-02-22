"Find the Longest Consecutive Sequence: Find the length of the longest consecutive sequence of integers."

nums = [100, 4, 200, 1, 3, 2]

if len(nums) == 0:
    print(0)
my_set = set(nums)
max_length = float("-inf")

for i in my_set:
    if i - 1 not in my_set:
        curr = i
        length = 1

        while curr + 1 in my_set:
            curr += 1
            length += 1

        max_length = max(length, max_length)
print(max_length)
