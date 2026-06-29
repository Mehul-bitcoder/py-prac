# bubble_sort


def bubble_sort(arr):
    arr_len = len(arr)

    for i in range(arr_len):
        for j in range(i + 1, arr_len):
            if arr[i] > arr[j]:
                arr[i], arr[j] = arr[j], arr[i]

    return arr


print("bubble sort", bubble_sort([5, 1, 2, 4]))


def selection_sort(arr):
    arr_len = len(arr)

    for i in range(arr_len):
        min = i
        for j in range(i, arr_len):
            if arr[j] < arr[min]:
                min = j

        arr[i], arr[min] = arr[min], arr[i]

    return arr


print("selection sort", selection_sort([5, 1, 2, 4]))


def insertion_sort(arr):
    arr_len = len(arr)
    for i in range(1, arr_len):
        curr = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > curr:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = curr

    return arr


print("insertion sort", insertion_sort([5, 1, 2, 4]))


def merge(left, right):
    i = 0
    j = 0
    result = []

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    left_sorted = merge_sort(left)
    right_sorted = merge_sort(right)

    return merge(left_sorted, right_sorted)


print("merge sort", merge_sort([5, 1, 2, 4]))


def partiton(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        part_index = partiton(arr, low, high)

        quick_sort(arr, low, part_index - 1)
        quick_sort(arr, part_index + 1, high)


arr = [5, 1, 2, 4]
quick_sort(arr, 0, len(arr) - 1 )
