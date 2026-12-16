# LC - 42


def trap(height: List[int]) -> int:
    lw = rw = 0
    n = len(height)
    ml = [0] * n
    mr = [0] * n

    for i in range(n):
        j = -i - 1  # iterating from back
        ml[i] = lw
        mr[j] = rw
        lw = max(lw, height[i])
        rw = max(rw, height[j])

    summ = 0
    for i in range(n):
        potn = min(ml[i], mr[i])
        summ += max(0, potn - height[i])

    return summ


if __name__ == "__main__":
    h1 = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    h2 = [4, 2, 0, 3, 2, 5]
    print(trap(h1))
    print(trap(h2))
