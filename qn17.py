"Find the Leader Elements: An element is a leader if it is greater than all elements to its right."

arr = [16, 17, 4, 3, 5, 2]
n = len(arr)
max_ = float("-inf")
res = set()
for j in range(n - 1, -1, -1):
    max_ = max(max_, arr[j])
    res.add(max_)
print(res)
