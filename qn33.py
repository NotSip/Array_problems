"Find Maximum Difference (j > i)"

arr = [2, 3, 10, 6, 4, 8, 1]


def max_diff(arr):
    if len(arr) < 2:
        return 0

    min_so_far = arr[0]
    max_diff = 0

    for i in range(1, len(arr)):
        current_diff = arr[i] - min_so_far
        max_diff = max(max_diff, current_diff)
        min_so_far = min(min_so_far, arr[i])

    return max_diff


print(max_diff(arr))
