import re

def check_palindrome(s:str):
    sanitise = re.sub(r'[^a-zA-Z0-9]', '', s.lower()) 
    left = 0
    right = len(sanitise) - 1

    while left < right: 
        left_char = sanitise[left]
        right_char = sanitise[right]

        if left_char == right_char:
            left += 1
            right -= 1
        else:
            return False
        
    return True


print(check_palindrome("A man, a plan, a canal: Panama"))


def maximum_sum(nums,k):
    left = 0 
    curr_sum = sum(nums[:k])
    max_sum = curr_sum

    for right in range(k,len(nums)):
        curr_sum -= nums[left]
        left += 1
        curr_sum += nums[right]
        right += 1

        max_sum = max(max_sum,curr_sum)

    return max_sum


nums = [2,1,5,1,3,2]
k = 3

print(maximum_sum([2,1,5,1,3,2],3))



def build_prefix_sum(nums):
    result = []
    curr_sum = 0

    for num in nums:
        curr_sum += num
        result.append(curr_sum)

    return result


print("prefix_sum",build_prefix_sum([1,2,3,4]))


# two pointer

nums = [2,7,11,15]
target = 9

def two_sum_target(nums,k):
    left = 0
    right = len(nums) - 1

    while left < right:
        curr_sum = nums[left] + nums[right]
        if curr_sum == k:
            return [left,right]
        elif curr_sum < k:
            left += 1
        else:
            right -= 1

print(two_sum_target(nums,target))

