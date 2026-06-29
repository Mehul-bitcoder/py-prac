def max_sum_subarr(arr,k):
    from collections import Counter
    freq = Counter(arr[:k])
    left = 0
    max_sum = 0
    curr_sum = sum(arr[:k])
    
    if len(freq) == k:
       max_sum = curr_sum
    
    for right in range(k,len(arr)):
        num = arr[right]
        freq[num] += 1
        curr_sum += num

        # slide window 
        left_ele = arr[left]
        curr_sum -= left_ele
        freq[left_ele] -= 1

        if freq[left_ele] == 0:
            del freq[left_ele]

        left += 1

        if len(freq) == k:
            max_sum = max(curr_sum,max_sum)

    return max_sum
        

print("distinctive sum",max_sum_subarr([1,5,4,2,9,9,9],3))


def sum_equal_k(nums,k):
    curr_sum = 0
    seen = {0: 1}
    count = 0

    for num in nums:
        curr_sum += num
        needed = curr_sum - k

        if needed in seen:
            count += seen[needed]

        seen[curr_sum] = seen.get(curr_sum,0) + 1

    return count


print("prefix",sum_equal_k([1,2,3],3))

def atmost(arr,k):
    left = 0
    count = 0
    curr_sum = 0

    for right in range(len(arr)):
        curr_sum += arr[right]

        while curr_sum > k:
            curr_sum -= arr[left]
            left += 1

        count += right - left + 1

    return count

def sum_equal_to_k(nums,k):
    return atmost(nums,k) - atmost(nums,k-1)

print("binary",sum_equal_to_k([1,0,1,0,1],2))





