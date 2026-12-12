
# Bubble Sort
def bubble_sort(arr):
    n = len(arr)

    for i in range(n-1):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


# Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)


# Main Program
print("1. Bubble Sort")
print("2. Quick Sort")

choice = int(input("Enter your choice: "))

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)

if choice == 1:
    result = bubble_sort(arr)
    print("Using Bubble Sort")

elif choice == 2:
    result = quick_sort(arr)
    print("Using Quick Sort")

else:
    result = None
    print("Invalid choice!")

if result is not None:
    print("Sorted Array:", result)
