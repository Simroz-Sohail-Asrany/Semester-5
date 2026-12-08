import random

def read_n():
    while True:
        try:
            n = int(input("Enter n (at least 10): "))
            if n >= 10:
                return n
        except ValueError:
            pass
        print("n must be a whole number >= 10")


def find_peak(A):
    lo, hi = 0, len(A) - 1
    reads = 0
    while lo < hi:
        mid = (lo + hi) // 2
        reads += 2                     
        if A[mid] < A[mid + 1]:         
            lo = mid + 1
        else:                          
            hi = mid
    return lo, reads


def random_unimodal(n):
    values = random.sample(range(1, 10 * n), n)
    peak = max(values)
    rest = [v for v in values if v != peak]
    left = sorted(v for v in rest if random.random() < 0.5)
    right = sorted((v for v in rest if v not in left), reverse=True)
    return left + [peak] + right


n = read_n()
text = input(f"Type {n} distinct numbers (up, then down) or press Enter for random: ").strip()
A = [int(x) for x in text.split()] if text else random_unimodal(n)

p, reads = find_peak(A)
print("Array      :", A)
print("Peak is at index", p, "with value", A[p], "- entries read:", reads)
print("Check      :", "correct" if A[p] == max(A) else "WRONG")