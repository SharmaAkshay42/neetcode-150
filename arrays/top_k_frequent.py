# LC - 347
import heapq
from typing import List


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    count = {}
    for num in nums:
        count[num] = 1 + count.get(num, 0)

    heap = []
    for num in count.keys():
        heapq.heappush(heap, (count[num], num))
        if len(heap) > k:
            heapq.heappop(heap)

    print(heap)

    res = []
    for i in range(k):
        res.append(heapq.heappop(heap)[1])
    return res


if __name__ == "__main__":
    n1 = [1, 1, 1, 2, 2, 3]
    k1 = 2
    n2 = [1, 2, 1, 2, 1, 2, 3, 1, 3, 1]
    k2 = 2
    n3 = [1, 2, 2, 3, 3, 3]
    k3 = 2
    print(top_k_frequent(n1, k1))
    print(top_k_frequent(n2, k2))
    print(top_k_frequent(n3, k3))
