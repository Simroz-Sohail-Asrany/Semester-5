
def merge_and_count(left, right):
    merged = []
    i = j = 0
    count = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            count += len(left) - i
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged, count


def count_inversions(arr):
    if len(arr) <= 1:
        return arr, 0

    mid = len(arr) // 2

    left, count1 = count_inversions(arr[:mid])
    right, count2 = count_inversions(arr[mid:])

    merged, count3 = merge_and_count(left, right)

    return merged, count1 + count2 + count3


n = int(input("Enter number of elements (minimum 10): "))

if n < 10:
    print("Input size must be at least 10.")
else:
    arr = []

    for i in range(n):
        num = float(input(f"Enter element {i + 1}: "))
        arr.append(num)

    sorted_arr, inversions = count_inversions(arr)

    print("\nOriginal Array:", arr)
    print("Sorted Array:", sorted_arr)
    print("Total Inversions:", inversions)
