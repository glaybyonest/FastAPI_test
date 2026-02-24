from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

feedbacks = []

class Feedback(BaseModel):
    name: str
    message: str

@app.post("/feedback")
async def submit_feedback(fb: Feedback):
    feedbacks.append(fb.dict())  
    return {"message": f"Feedback received. Thank you, {fb.name}."}