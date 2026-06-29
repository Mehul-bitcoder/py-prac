
# sliding window pattern: 

def longest_substr(s):
    max_len = 0
    left = 0
    seen = {}
    max_len_str = ""

    for right in range(len(s)):
        char = s[right]
        
        if char in seen:
            left = max(left,seen[char]+1)

        seen[char] = right
        max_len = max(max_len, right - left + 1)

        # if right - left + 1 > max_len:
        #     max_len_str = s[left:right+1]

    # print("max_len_str",max_len_str )
    return max_len

print("longest_str",longest_substr("abcabcbc")) 


def max_sum_array(arr,k):
    left = 0
    max_sum = 0
    curr_sum = sum(arr[left:k])
    max_sum = curr_sum
    right = k
    
    while right < len(arr):
        curr_sum = curr_sum - arr[left]
        left +=1
        curr_sum = curr_sum + arr[right]    
        right +=1
        max_sum = max(max_sum,curr_sum)
    
    return max_sum

# test case 1
# arr = [5, 1, 5, 1, 3, 2]
# k = 3

# test case 2 
arr = [4, 2, 1, 7, 8, 1, 2, 8, 1, 0]
k = 3

print("max_sum",max_sum_array(arr,k))