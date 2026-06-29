# abcabcbb
def longest_unique_substring(s):
    longest_str = ""
    temp = ""

    for char in s:
        if char not in temp:
            temp += char
        else:
            if len(temp) > len(longest_str):
                longest_str = temp

            index = temp.index(char) + 1
            temp = temp[index:]
            temp += char

    return longest_str


print(longest_unique_substring("abcabcbb"))


def max_consecutive_ones(nums):
    count = 0
    max = 0

    for i in nums:
        if i == 1:
            count += 1
            if max < count:
                max = count
        else:
            count = 0

    return max


# print(max_consecutive_ones([1,1,0,1,1,1,0,1,1]))

# [1,2,3,2,2]

# a = {
# 1: 0,
# 2: 3,
# 3: 1,
# }


def add_value(dict, key):
    if key in dict:
        dict[key] += 1
    else:
        dict[key] = 1
    return dict


def add_total(dict):
    lst = list(dict.values())
    count = 0
    for i in lst:
        count += i

    return count


def longest_subarray(input):
    freq = {}
    max_count = 0
    for i in input:
        if len(freq) < 2:
            freq = add_value(freq, i)
        else:
            freq = add_value(freq, i)
            while len(freq) > 2:
                left_element = list(freq.keys())[0]
                freq[left_element] -= 1

                if freq[left_element] == 0:
                    del freq[left_element]

            if max_count < add_total(freq):
                max_count = add_total(freq)

    return max_count


# print(longest_subarray([1,2,3,2,2]))

# sliding window approach
def longest_subarray(nums):
    freq = {}
    left = 0
    max_length = 0

    for right in range(len(nums)):
        num = nums[right]
        freq[num] = freq.get(num, 0) + 1

        while len(freq) > 2:
            left_num = nums[left]
            freq[left_num] -= 1

            if freq[left_num] == 0:
                del freq[left_num]

            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length


print(longest_subarray([1, 2, 3, 2, 3, 2, 4]))


# def reverse_string(s:str):
#     strList = list(s)
#     strList.reverse()
#     newStr = "".join(strList)

#     print(newStr)


def reverse_string(s: str):
    newStr = ""
    for i in range(len(s)):
        newStr += s[len(s) - i - 1]
        print("newStr", newStr)


reverse_string("hello")

