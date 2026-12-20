# LC 121


def maxProfit(prices: List[int]) -> int:
    # l, r = current_price, future_price
    l, r, n = 0, 1, len(prices)
    mp = 0  # max profit

    while r < n:
        # If profit -> find max profit
        if prices[l] < prices[r]:
            p = prices[r] - prices[l]
            mp = max(p, mp)
        # Else -> try again
        else:
            l = r
        r += 1

    return mp


if __name__ == "__main__":
    p1 = [7, 1, 5, 3, 6, 4]
    p2 = [7, 6, 4, 3, 1]
    print(maxProfit(p1))
    print(maxProfit(p2))
