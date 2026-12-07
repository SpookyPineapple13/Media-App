from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Annotated

app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:3000/client"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ProfileRequest(BaseModel):
    username: str = ""
    email: str = ""
    password: str = ""

@app.get("/hello")
def hello():
    return {"message": "Hello, World!"}

@app.post("/create_user")
def create_user(data : Annotated[ProfileRequest, Form()]):
    # Here you can implement the logic to create a user profile
    # For now, we will just return the received data as a response
    return {
        "message": "User profile created successfully",
        "username": data.username,
        "email": data.email,
        "password": data.password
    }