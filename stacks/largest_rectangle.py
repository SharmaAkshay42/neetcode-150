# LC - 84


def largestRectangleArea(self, heights: list[int]) -> int:
    n = len(heights)
    stk = []
    max_area = 0

    for i, height in enumerate(heights):
        start = i
        while stk and height < stk[-1][0]:
            h, j = stk.pop()
            w = i - j
            a = h * w
            max_area = max(a, max_area)
            start = j
        stk.append((height, start))

    while stk:
        h, j = stk.pop()
        w = n - j
        max_area = max(max_area, h * w)

    return max_area


if __name__ == "__main__":
    h1 = [2, 1, 5, 6, 2, 3]
    h2 = [2, 4]
    print(largestRectangleArea(h1))
    print(largestRectangleArea(h2))
