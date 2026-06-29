def longest_subsing_k(s,k):
    left = 0
    seen = {}
    max_len = 0
    unique_count = set(s)
    if k == 0:
        return 0
    
    if k >= len(unique_count):
        return len(s)

    for right in range(len(s)):
        ele = s[right]
        seen[ele] = seen.get(ele,0) + 1
        

        while len(seen) > k:
            left_ele = s[left]
            seen[left_ele] -= 1

            if(seen[left_ele] == 0):
                del seen[left_ele]

            left+= 1
            
        max_len = max(max_len, right - left + 1)
    
    return max_len


print(longest_subsing_k("aabacbebebe",3))


def minimum_window(s,t):
    left = 0
    countT = {}
    window = {}
    min_len = float('inf')
    have = 0
    need = len(set(t))
    result = ""

    for i in t: 
        countT[i] = countT.get(i,0) + 1

    # expand
    for right in range(len(s)):
        char = s[right]
        window[char] = window.get(char,0) + 1

        if char in countT and window[char] == countT[char]:
            have += 1
        
        while have == need:
            left_char = s[left]
            min_len = min(min_len, right - left + 1)
            result = s[left:right+1] if min_len == right - left + 1 else result
            window[left_char] -= 1

            if left_char in countT and window[left_char] < countT[left_char]:
                have -= 1
            
            left += 1

    return result

print("hello",minimum_window("aaabdabcefaecbef","bef"))