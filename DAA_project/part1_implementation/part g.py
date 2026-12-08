import random

def read_n():
    while True:
        try:
            n = int(input("Enter number of days n (at least 10): "))
            if n >= 10:
                return n
        except ValueError:
            pass
        print("n must be a whole number >= 10")


def best_trade(p, lo, hi):
    if lo == hi:
        return 0, None, None, lo, lo
    mid = (lo + hi) // 2
    L = best_trade(p, lo, mid)
    R = best_trade(p, mid + 1, hi)
    cross = (p[R[4]] - p[L[3]], L[3], R[4])
    best = max((L[0], L[1], L[2]), (R[0], R[1], R[2]), cross, key=lambda t: t[0])
    if best[0] <= 0:
        best = (0, None, None)
    min_day = L[3] if p[L[3]] <= p[R[3]] else R[3]
    max_day = L[4] if p[L[4]] >= p[R[4]] else R[4]
    return best[0], best[1], best[2], min_day, max_day


def brute_force(p):
    best = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            best = max(best, p[j] - p[i])
    return best


n = read_n()
text = input(f"Type {n} daily prices separated by spaces (or press Enter for random): ").strip()
p = [int(x) for x in text.split()] if text else [random.randint(1, 100) for _ in range(n)]

profit, buy, sell, _, _ = best_trade(p, 0, len(p) - 1)
print("Prices:", p)
if buy is None:
    print("No way to make money in these days.")
else:
    print(f"Buy on day {buy + 1} (price {p[buy]}), sell on day {sell + 1} "
          f"(price {p[sell]}), profit per share = {profit}")
print("Brute force check (best profit):", brute_force(p))