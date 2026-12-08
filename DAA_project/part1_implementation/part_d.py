
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def quicksort(arr, low, high):
    if low < high:
        pivot_index = partition(arr, low, high)

        quicksort(arr, low, pivot_index - 1)
        quicksort(arr, pivot_index + 1, high)


n = int(input("Enter number of elements (minimum 10): "))

if n < 10:
    print("Input size must be at least 10.")
else:
    arr = []

    for i in range(n):
        num = float(input(f"Enter element {i + 1}: "))
        arr.append(num)

    print("\nOriginal Array:", arr)

    quicksort(arr, 0, n - 1)

    print("Sorted Array:", arr)
