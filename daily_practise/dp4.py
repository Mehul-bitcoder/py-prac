def atmost(arr,k):
    if k <= 1:
        return 0

    count = 0
    left = 0
    curr_mul = 1

    for right in range(len(arr)):
        num = arr[right]
        curr_mul *= num

        while curr_mul >= k:
            curr_mul //= arr[left]
            left +=1

        count += right - left + 1

    return count


def product_less_k(arr,k):
    return atmost(arr,k)


# print("check",product_less_k([10,5,2,6],100))
print("check",product_less_k([2,5,3,10],30))


def minimum_sub_arr(arr,k):
    left = 0
    total_sum = sum(arr)
    window_size = len(arr) - k
    window_sum = sum(arr[left:window_size])
    min_sum = window_sum
    right = window_size

    while right < len(arr):
        window_sum -= arr[left]
        left+=1
        window_sum += arr[right]
        right+=1 

        min_sum = min(min_sum,window_sum)

    return total_sum - min_sum

print("min sum",minimum_sub_arr([1,2,3,4,5,6,1],3))


def number_of_nice_subarrays(nums, k):
    count = 0
    curr_sum = 0
    seen = {0: 1}

    for num in nums:

        curr_sum += num % 2   # 1 if odd, 0 if even

        if (curr_sum - k) in seen:
            count += seen[curr_sum - k]

        seen[curr_sum] = seen.get(curr_sum, 0) + 1

    return count


print("print",number_of_nice_subarrays([1,1,2,1,1],3))