# bubble sort

def bubble_sort(nums):
    num_len = len(nums)
    for i in range(num_len):
        for j in range(i+1,num_len):
            if(nums[i] > nums[j]):
                # temp = nums[i]
                # nums[i] = nums[j]
                # nums[j] = temp
                
                # Python's tuple unpacking swap (no temp variable needed!)
                nums[i], nums[j] = nums[j], nums[i]

    return nums


print("bubble_sort",bubble_sort([5,1,2,4]))


def selection_sort(nums):
    num_len = len(nums)
    min_index = 0

    for i in range(num_len):
        for j in range(i+1,num_len):
            if(nums[j] < nums[min_index]):
                min_index = j
        nums[i],nums[min_index] = nums[min_index],nums[i]

    return nums


print("selection_sort",selection_sort([5,1,2,4]))


def insertion_sort(arr):
    arr_length = len(arr)

    for i in range(1,arr_length):
        current = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > current:
            arr[j+1] = arr[j]
            j -= 1

        arr[j+1] = current
        
    return arr


print("insertion",insertion_sort([5,1,2,4]))


def merge(left,right):
    result = []
    i = 0
    j = 0
    
    while i < len(left) and j < len(right):
        if(left[i] < right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j+=1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j+=1

    return result



def merge_sort(arr):
    # base case
    if len(arr) <= 1:
        return arr

    # divide
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    # recurse

    left_sorted = merge_sort(left)
    right_sorted = merge_sort(right)

    # merge
    return merge(left_sorted,right_sorted)


print("merge_sort",merge_sort([8,3,2,4]))



def partition(arr,low,high):

    # pivot = arr[high]
    mid = (low + high) // 2
    arr[mid],arr[high] = arr[high],arr[mid]
    
    pivot = arr[high]
    i = low - 1

    for j in range(low,high):
        if arr[j] < pivot:
            i+= 1
            arr[i],arr[j] = arr[j],arr[i]

    arr[i + 1],arr[high] = arr[high],arr[i+1]

    return i + 1


def quick_sort(arr,low,high):
    if low < high:
        part_index = partition(arr,low,high)

        quick_sort(arr,low, part_index - 1)
        quick_sort(arr,part_index + 1, high)


arr = [9,4,8,3,1,2]
quick_sort(arr,0,len(arr)-1)
print("quick sort",arr)