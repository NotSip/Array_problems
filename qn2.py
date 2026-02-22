"Find the Maximum & Minimum Element"

nums = [77, 18, 20, 22, 85, 6, 48, 64, 75, 68]

min_ = float("inf")
max_ = float("-inf")

for i in nums:
    min_ = min(min_, i)
    max_ = max(max_, i)
print(min_)
print(max_)
