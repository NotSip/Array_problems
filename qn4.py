"Find the Second Largest Element"

nums = [77, 18, 20, 22, 85, 6, 48, 64, 75, 68]

max_element = 0
second_max = 0

for i in nums:
    max_element = max(max_element, i)

for j in nums:
    if j > second_max and j < max_element:
        second_max = j

print(second_max)
