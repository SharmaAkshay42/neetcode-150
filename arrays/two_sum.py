# LC - 1
from typing import *


def twoSum(nums: List[int], target: int) -> List[int]:
    map = {}

    for i, v in enumerate(nums):
        diff = target - v
        if diff in map:
            return [map[diff], i]
        map[v] = i

    return []


if __name__ == "__main__":
    n1 = [3, 4, 5, 6, 7]
    t1 = 11
    n2 = [4, 5, 6]
    t2 = 10
    print(twoSum(n1, t1))
    print(twoSum(n2, t2))
