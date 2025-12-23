def insertion_sort(arr):
    # Loop through elements starting from index 1
    for i in range(1, len(arr)):
        key = arr[i]      # Current element to be placed correctly
        j = i - 1

        # Shift elements that are greater than key to the right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # Place key at its correct position
        arr[j + 1] = key


# Given input list
arr = [5, 3, 4, 1]

print("Original list:", arr)
insertion_sort(arr)
print("Sorted list:", arr)
