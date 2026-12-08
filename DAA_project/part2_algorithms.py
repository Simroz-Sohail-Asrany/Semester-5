import math
import sys

sys.setrecursionlimit(10000)
if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

dist_count = 0
base_count = 0
call_count = 0


def distance(p, q):
    global dist_count
    dist_count += 1
    return math.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)


def brute_force_closest(points):
    best = float('inf')
    best_pair = None
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = distance(points[i], points[j])
            if d < best:
                best, best_pair = d, (points[i], points[j])
    return best, best_pair


def closest_rec(px):
    n = len(px)
    if n <= 3:
        d, pair = brute_force_closest(px)
        return d, pair, sorted(px, key=lambda p: p[1])
    mid = n // 2
    mid_x = px[mid][0]
    d_left, pair_left, y_left = closest_rec(px[:mid])
    d_right, pair_right, y_right = closest_rec(px[mid:])
    if d_left <= d_right:
        d, pair = d_left, pair_left
    else:
        d, pair = d_right, pair_right
    py = []
    i = j = 0
    while i < len(y_left) and j < len(y_right):
        if y_left[i][1] <= y_right[j][1]:
            py.append(y_left[i])
            i += 1
        else:
            py.append(y_right[j])
            j += 1
    py = py + y_left[i:] + y_right[j:]
    strip = []
    for p in py:
        if abs(p[0] - mid_x) < d:
            strip.append(p)
    for a in range(len(strip)):
        b = a + 1
        while b < len(strip) and strip[b][1] - strip[a][1] < d:
            dd = distance(strip[a], strip[b])
            if dd < d:
                d, pair = dd, (strip[a], strip[b])
            b += 1
    return d, pair, py


def closest_pair(points):
    global dist_count
    dist_count = 0
    px = sorted(points)
    d, pair, _ = closest_rec(px)
    return d, pair


def karatsuba(x, y):
    global base_count, call_count
    call_count += 1
    if x < 10 or y < 10:
        base_count += 1
        return x * y
    n = max(len(str(x)), len(str(y)))
    m = n // 2
    p = 10 ** m
    a = x // p
    b = x % p
    c = y // p
    d = y % p
    z2 = karatsuba(a, c)
    z0 = karatsuba(b, d)
    z1 = karatsuba(a + b, c + d) - z2 - z0
    return z2 * p * p + z1 * p + z0


if __name__ == '__main__':
    pts = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4), (60, 70), (45, 55), (80, 20), (90, 90)]
    print('Closest Pair Test:', closest_pair(pts), '| calculations:', dist_count)
    base_count = call_count = 0
    x, y = 12345678, 87654321
    print('Karatsuba Test:', karatsuba(x, y), '| calls:', call_count, '| base calls:', base_count)
