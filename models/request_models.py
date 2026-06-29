from pydantic import BaseModel

class SentenceRequest(BaseModel):
    sentence: str
    

class TopKWordsRequest(BaseModel):
    sentence: str
    k: int = 1