def longest_substring(s):
    left = 0
    seen = {}
    max_length = 0

    for right in range(len(s)):
        char = s[right]

        if char in seen:
            left = max(left,seen[char] + 1)

        seen[char] = right

        max_length = max(max_length,right-left + 1)

    return max_length

# print(longest_substring("abcabcbb"))


def subarray_sum_k(nums,k):
    count = 0
    curr_sum = 0
    seen = {0:1}

    for num in nums:
        curr_sum += num
        remainder = curr_sum - k

        if remainder in seen:
            count += seen[remainder]

        seen[curr_sum] = seen.get(curr_sum,0) + 1

    return count

# print(subarray_sum_k([1,1,1],2))


# using sliding window
def atmost(nums,k):
    left = 0
    count = 0
    curr_sum = 0

    for right in range(len(nums)):
        curr_sum += nums[right]

        while curr_sum > k:
            curr_sum -= nums[left]
            left+= 1

        count += right - left + 1 

    return count


# print(atmost([1,1,1],2) - atmost([1,1,1],1))


def container_area(nums):
    left = 0
    right = len(nums) - 1
    area = 0

    while left < right:
        width = right - left
        height = min(nums[left],nums[right])

        area = max(area,width * height)

        if nums[left] < nums[right]:
            left += 1
        else:
            right -= 1

    return area


print(container_area([1,8,6,2,5,4,8,3,7]))
