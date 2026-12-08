import random

queries = 0

def read_n():
    while True:
        try:
            n = int(input("Enter n = values in EACH database (at least 10): "))
            if n >= 10:
                return n
        except ValueError:
            pass
        print("n must be a whole number >= 10")


def query(db, k):                 
    global queries
    queries += 1
    return db[k - 1]


def kth_smallest(A, B, k):
    """k-th smallest of all values in A and B, using only query()."""
    n = len(A)
    i, j = 0, 0                 
    while True:
        if i == n:                
            return query(B, j + k)
        if j == n:               
            return query(A, i + k)
        if k == 1:
            return min(query(A, i + 1), query(B, j + 1))
        h = min(k // 2, n - i, n - j)
        a = query(A, i + h)        
        b = query(B, j + h)        
        if a < b:                 
            i += h
        else:
            j += h
        k -= h


n = read_n()
values = random.sample(range(1, 20 * n), 2 * n)
A = sorted(values[:n])
B = sorted(values[n:])

median = kth_smallest(A, B, n)
print("Database 1:", A)
print("Database 2:", B)
print("Median (n-th smallest of the 2n values):", median)
print("Number of queries used                 :", queries)
print("Check by sorting everything            :", sorted(A + B)[n - 1])