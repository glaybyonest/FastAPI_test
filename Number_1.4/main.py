from fastapi import FastAPI
from models import User

app = FastAPI()

user = User(name="Сецков Даниил", id=1)

@app.get("/users")
async def get_user():
    return user