def subarray_sum(arr,k):
    seen = {0:1}
    count = 0
    curr_sum = 0

    for num in arr:
        curr_sum += num
        
        needed = curr_sum - k

        if needed in seen:
            count += seen[needed]

        seen[curr_sum] = seen.get(curr_sum,0) + 1
    print("seen",seen)
    return count


# print("check",subarray_sum([1,1,1,1],2))
print("check",subarray_sum([1,2,3,4,5],5))

        
def modulo_sum(arr,k):
    seen = {0:1}
    count = 0
    curr_sum = 0

    for num in arr:
        curr_sum += num
        
        remainder = curr_sum % k

        if remainder in seen:
            count += seen[remainder]

        seen[remainder] = seen.get(remainder,0) + 1
    
    return True if count > 0 else False


print("modulo",modulo_sum([23,2,6,4,7],13))