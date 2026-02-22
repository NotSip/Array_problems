"Find the Kth Smallest Element"

import heapq
from typing import List


def findKthLargest_heap(nums: List[int], k: int) -> int:
    heap = nums[:k]
    heapq.heapify(heap)

    for num in nums[k:]:
        if num > heap[0]:
            heapq.heappop(heap)
            heapq.heappush(heap, num)

    return heap[0]


print(findKthLargest_heap([3, 2, 1, 5, 6, 4], 2))
