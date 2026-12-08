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


def sort_and_count(A):
    if len(A) <= 1:
        return A, 0
    mid = len(A) // 2
    L, x = sort_and_count(A[:mid])
    R, y = sort_and_count(A[mid:])

    z, j = 0, 0
    for i in range(len(L)):
        while j < len(R) and L[i] > 2 * R[j]:
            j += 1
        z += j

    merged, i, j = [], 0, 0
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            merged.append(L[i]); i += 1
        else:
            merged.append(R[j]); j += 1
    merged += L[i:] + R[j:]
    return merged, x + y + z


def brute_force(A):
    return sum(1 for i in range(len(A)) for j in range(i + 1, len(A)) if A[i] > 2 * A[j])


n = read_n()
text = input(f"Type {n} numbers separated by spaces (or press Enter for random): ").strip()
A = [int(v) for v in text.split()] if text else [random.randint(1, 50) for _ in range(n)]

_, count = sort_and_count(A)
print("Array                          :", A)
print("Significant inversions (D&C)   :", count)
print("Significant inversions (brute) :", brute_force(A))