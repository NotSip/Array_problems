"Check if Two Arrays Are Equal: if two arrays contain the same elements"

from collections import Counter

arr1 = [1, 2, 2]
arr2 = [2, 1, 2]


def equal_array(arr1, arr2):
    return Counter(arr1) == Counter(arr2)


print(equal_array(arr1, arr2))
