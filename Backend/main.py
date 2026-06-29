from fastapi import  FastAPI
from fastapi.middleware.cors import CORSMiddleware
from chatbot import get_response
from pydantic import BaseModel

app=FastAPI()

app.add_middleware(

    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
    )


class ChatRequest(BaseModel):
    message:str
    thread_id:str


@app.post("/chat",)
def chat_response(req:ChatRequest):
    response=get_response(
        message=req.message,
        thread_id=req.thread_id
    )
    return {"response":response}




