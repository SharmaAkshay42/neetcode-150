# LC - 238
from typing import List


def productExceptSelf(nums: List[int]) -> List[int]:
    res = [1] * (len(nums))

    prefix = 1
    for i in range(len(nums)):
        res[i] = prefix
        prefix = prefix * nums[i]

    postfix = 1
    for i in range(len(nums) - 1, -1, -1):
        res[i] = res[i] * postfix
        postfix = postfix * nums[i]

    return res


if __name__ == "__main__":
    n1 = [1, 2, 4, 6]
    n2 = [-1, 0, 1, 2, 3]
    print(productExceptSelf(n1))
    print(productExceptSelf(n2))
