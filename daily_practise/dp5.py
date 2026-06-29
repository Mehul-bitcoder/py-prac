def longest_repeating_char(s,k):
    freq = {}
    max_freq = 0
    left = 0
    max_len = 0

    for right in range(len(s)):
        char = s[right]
        freq[char] = freq.get(char,0) + 1
        max_freq = max(max_freq,freq[char])

        while ((right - left + 1) - max_freq) > k:
            freq[s[left]] -= 1  #important line
            left+= 1

        max_len = max(max_len,right - left + 1)
    
    return max_len


print("char",longest_repeating_char("AABABBA",1))
# print("char",longest_repeating_char("ABAB",2))


def p_anagrams(s,p):
    window_size = len(p)
    left = 0
    p_dict = {ch: p.count(ch) for ch in set(p)}
    right = window_size
    results = []

    while right <= len(s):
        curr_window_str = s[left:right]
        curr_window = {ch: curr_window_str.count(ch) for ch in set(curr_window_str)}
        if (curr_window == p_dict):
            results.append(right - window_size)
        
        left += 1
        right += 1

    return results

# print("p anagrams",p_anagrams("cbaebabacd","abc"))


def p_anagram_opt(s,p):
    from collections import Counter

    p_count = Counter(p)
    window = Counter()
    left = 0
    res = []
    k = len(p)

    for right in range(len(s)):
        # add the current character to the window
        window[s[right]] += 1

        # if the window size exceeds k, remove the leftmost character
        if right - left + 1 > k:
            window[s[left]] -= 1
            if window[s[left]] == 0:
                del window[s[left]]
            left += 1

        # if the current window matches the p_count, record the starting index
        if window == p_count:
            res.append(left)

    return res

print("p anagram opt",p_anagram_opt("cbaebabacd","abc"))