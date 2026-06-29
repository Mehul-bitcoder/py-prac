def count_words_frequency(sentence: str):
    new_arr = sentence.lower().split(" ")
    word_freq = {}

    for curr_word in new_arr:
        word_freq[curr_word] = word_freq.get(curr_word, 0) + 1

    return word_freq



def reverse_sentence(sentence:str):
    new_arr = sentence.split(" ")
    rev_arr = reversed(new_arr)
    return " ".join(rev_arr)



def most_freq_word(sentence:str):
    freq_map = count_words_frequency(sentence)
    max_word = None
    max_count = 0

    for word,count in freq_map.items():
        if count > max_count:
            max_word = word
            max_count = count

    return max_word


def top_k_words(sentence: str, k: int = 1):
    freq_map = count_words_frequency(sentence)

    sorted_arr = sorted(
        freq_map.items(),
        key=lambda x: (-x[1], x[0])
    )

    k = min(k, len(sorted_arr))
    result_arr = sorted_arr[:k]

    return [
        {"word": word, "count": count}
        for word, count in result_arr
    ]

