# LC - 853

from typing import List


def carFleet(target: int, position: List[int], speed: List[int]) -> int:
    pair = [[p, s] for p, s in zip(position, speed)]
    stack = []

    for p, s in sorted(pair)[::-1]:
        stack.append((target - p) / s)
        if len(stack) >= 2 and stack[-1] <= stack[-2]:
            stack.pop()

    return len(stack)


if __name__ == "__main__":
    t1 = 12
    p1 = [10, 8, 0, 5, 3]
    s1 = [2, 4, 1, 1, 3]
    t2 = 10
    p2 = [3]
    s2 = [3]
    t3 = 100
    p3 = [0, 2, 4]
    s3 = [4, 2, 1]

    print(carFleet(t1, p1, s1))
    print(carFleet(t2, p2, s2))
    print(carFleet(t3, p3, s3))
