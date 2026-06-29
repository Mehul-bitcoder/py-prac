def build_prefix(nums):
    prefix = [0] * len(nums)
    prefix[0] = nums[0]

    for i in range(1, len(nums)):
        prefix[i] = prefix[i - 1] + nums[i]

    return prefix


nums = [1, 3, 5, 7]
prefix = build_prefix(nums)

def find_sum(prefix, L, R):
    if L == 0:
        return prefix[R]

    return prefix[R] - prefix[L - 1]

print(prefix)
print("sum",find_sum(prefix, 2, 3))




def find_k(nums,k):
    count = 0
    seen = {0:1}
    curr_sum = 0

    for num in nums:
        curr_sum += num
        diff = curr_sum - k

        if diff in seen: 
            count += seen[diff]

        seen[curr_sum] = seen.get(curr_sum,0) + 1

    print("seen",seen)

    return count


val = find_k([1,2,3],5)
# val = find_k([1, 2, 1, 2, 1],3)
# val = find_k(nums = [1, -1, 1, -1], k = 0)

print("val",val)


# longest subarray with sum k
def longestSubarray(nums, k):
    seen = {0: -1}
    prefix_sum = 0
    max_len = 0

    for i, num in enumerate(nums):
        prefix_sum += num
        
        needed = prefix_sum - k
        
        if needed in seen:
            max_len = max(max_len, i - seen[needed])
        
        # store only first occurrence
        if prefix_sum not in seen:
            seen[prefix_sum] = i

    return max_len
