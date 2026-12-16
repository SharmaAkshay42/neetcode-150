from typing import List


def longestConsecutive(nums: list[int]) -> int:
    s = set(nums)
    longest = 0
    for num in s:
        if num - 1 not in s:
            next_num = num + 1
            length = 1
            while next_num in s:
                length += 1
                next_num += 1
            longest = max(length, longest)

    return longest


if __name__ == "__main__":
    n1 = [100, 4, 200, 1, 3, 2]
    n2 = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    n3 = [1, 0, 1, 2]

    print(longestConsecutive(n1))
    print(longestConsecutive(n2))
    print(longestConsecutive(n3))
