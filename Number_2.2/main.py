from fastapi import FastAPI
from pydantic import BaseModel, field_validator, Field
from typing import List

app = FastAPI()

feedbacks = []

class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator('message')
    def no_forbidden_words(cls, v):
        forbidden = ["кринж", "рофл", "вайб"]
        lower_msg = v.lower()
        for word in forbidden:
            if word in lower_msg:
                raise ValueError("Использование недопустимых слов")
        return v

@app.post("/feedback")
async def submit_feedback(fb: Feedback):
    feedbacks.append(fb.model_dump()) 
    return {"message": f"Спасибо, {fb.name}! Ваш отзыв сохранён."}