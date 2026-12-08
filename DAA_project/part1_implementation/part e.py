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


def closest(S, lo, hi):
    if lo == hi:                                 
        return float("inf"), None
    if hi == lo + 1:                             
        return S[hi] - S[lo], (S[lo], S[hi])
    mid = (lo + hi) // 2
    left = closest(S, lo, mid)                   
    right = closest(S, mid + 1, hi)            
    cross = (S[mid + 1] - S[mid], (S[mid], S[mid + 1]))  
    return min(left, right, cross, key=lambda t: t[0])


def brute_force(A):
    return min(abs(A[i] - A[j]) for i in range(len(A)) for j in range(i + 1, len(A)))


n = read_n()
text = input(f"Type {n} numbers separated by spaces (or press Enter for random): ").strip()
if text:
    A = [float(x) for x in text.split()]
else:
    A = [random.randint(0, 1000) for _ in range(n)]

S = sorted(A)                                    
d, pair = closest(S, 0, len(S) - 1)              

print("Numbers             :", A)
print("Closest pair (D&C)  :", pair, " difference =", d)
print("Brute force check   :", brute_force(A))