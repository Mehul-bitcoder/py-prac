from fastapi import FastAPI
from services.text_services import count_words_frequency, most_freq_word,top_k_words
from models.request_models import SentenceRequest,TopKWordsRequest

app = FastAPI()



@app.post("/count-words-frequency")
def get_word_frequency(request: SentenceRequest):
    if not request.sentence.strip():
        return {
            "success": False,
            "error": "Sentence is required"
        }


    return {
        "success": True,
        "data": count_words_frequency(request.sentence)
    }


@app.post("/most-frequent")
def get_most_frequent_word(request: SentenceRequest):
    if not request.sentence.strip():
        return {"success": False, "error": "Sentence is required"}

    word, count = most_freq_word(request.sentence)

    return {
        "success": True,
        "data": {
            "word": word,
            "count": count
        }
    }

@app.post("/top_k_words")
def get_top_k_words(request: TopKWordsRequest):

    if not request.sentence.strip():
        return {"success": False, "error": "Sentence is required"}

    if request.k <= 0:
        return {"success": False, "error": "k must be a positive integer"}

    result = top_k_words(request.sentence,request.k)

    return {
        "success": True,
        "data": result
    }
