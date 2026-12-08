
def max_min(arr, low, high):
    if low == high:
        return arr[low], arr[low]

    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        return arr[high], arr[low]

    mid = (low + high) // 2

    min1, max1 = max_min(arr, low, mid)
    min2, max2 = max_min(arr, mid + 1, high)

    return min(min1, min2), max(max1, max2)


n = int(input("Enter number of elements (minimum 10): "))

if n < 10:
    print("Input size must be at least 10.")
else:
    arr = []

    for i in range(n):
        num = float(input(f"Enter element {i + 1}: "))
        arr.append(num)

    minimum, maximum = max_min(arr, 0, n - 1)

    print("\nMinimum:", minimum)
    print("Maximum:", maximum)
