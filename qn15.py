"Find Union of Two Arrays"

arr1 = [1, 2, 3]
arr2 = [4, 5, 6]


def union_sets_step(arr1, arr2):
    unique1 = set(arr1)
    unique2 = set(arr2)
    return sorted(list(unique1 | unique2))


print(union_sets_step(arr1, arr2))
