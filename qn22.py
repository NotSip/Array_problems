"Find All Subarrays"

arr = [1, 2, 3]


def find_all_subarrays(arr):
    result = []
    for i in range(len(arr)):
        current = []
        for j in range(i, len(arr)):
            current.append(arr[j])
            result.append(current.copy())

    return result


print(find_all_subarrays(arr))
