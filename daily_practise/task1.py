sentence = "This world is as cruel as witch this this"

# def count_words_frequency(sentence: str):
#     new_arr = sentence.lower().split(" ")
#     word_freq = {}

#     for i in range(len(new_arr)):
#         curr_word = new_arr[i]
#         if curr_word in word_freq:
#             word_freq[curr_word] = word_freq.get(curr_word, 0) + 1
#         else: 
#             word_freq[curr_word] = 1

#     return word_freq

# print("word freq map",count_words_frequency(sentence))


# def reverse_sentence(sentence:str):
#     new_arr = sentence.split(" ")
#     new_str = ""

#     for i in range(len(new_arr)): 
#         new_str += new_arr[len(new_arr) - i - 1] + " "

#     return new_str


# print("sentence", reverse_sentence(sentence))


# def most_freq_word(sentence:str):
#     freq_map = count_words_frequency(sentence)
#     most_used = {}
#     for i in freq_map:
#        if len(most_used) <= 0:
#            most_used[i] = freq_map[i]
#        else:
#            if(freq_map[i] > list(most_used.values())[0]):
#                most_used = {
#                    i: freq_map[i]
#                }
#     print(most_used)

# most_freq_word(sentence)


# optimised way

def count_words_frequency(sentence: str):
    new_arr = sentence.lower().split(" ")
    word_freq = {}

    for curr_word in new_arr:
        word_freq[curr_word] = word_freq.get(curr_word, 0) + 1

    return word_freq


# print("word freq map",count_words_frequency(sentence))

def reverse_sentence(sentence:str):
    new_arr = sentence.split(" ")
    rev_arr = reversed(new_arr)
    return " ".join(rev_arr)


# print("sentence", reverse_sentence(sentence))


def most_freq_word(sentence:str):
    freq_map = count_words_frequency(sentence)
    max_word = None
    max_count = 0

    for word,count in freq_map.items():
        if count > max_count:
            max_word = word
            max_count = count

    return max_word

   
# print("most freq word",most_freq_word(sentence))