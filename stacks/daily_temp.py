# LC - 739

from typing import *


def dailyTemperatures(temperatures: List[int]) -> List[int]:
    res = [0] * len(temperatures)
    stack = []

    for i, v in enumerate(temperatures):
        while stack and v > stack[-1][0]:
            temp, idx = stack.pop()
            res[idx] = i - idx
        stack.append([v, i])

    return res


if __name__ == "__main__":
    t1 = [73, 74, 75, 71, 69, 72, 76, 73]
    t2 = [30, 40, 50, 60]
    t3 = [30, 60, 90]
    print(dailyTemperatures(t1))
    print(dailyTemperatures(t2))
    print(dailyTemperatures(t3))
