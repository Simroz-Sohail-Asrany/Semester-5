
def power(a, n):
    if n == 1:
        return a

    half = power(a, n // 2)

    if n % 2 == 0:
        return half * half
    else:
        return a * half * half


a = int(input("Enter base (a): "))
n = int(input("Enter positive exponent (n): "))

if n < 1:
    print("Exponent must be a positive integer.")
else:
    result = power(a, n)
    print("\nResult:", result)
