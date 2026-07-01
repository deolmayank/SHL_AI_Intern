from fastapi import FastAPI
from pydantic import BaseModel

from chat_service import get_ai_response

app = FastAPI()


# ----------------------------
# Request Models
# ----------------------------

class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


# ----------------------------
# Health API
# ----------------------------

@app.get("/health")
def health():
    return {
        "status": "ok"
    }


# ----------------------------
# Chat API
# ----------------------------
@app.post("/chat")
def chat(request: ChatRequest):

    # User ka last message
    user_message = request.messages[-1].content

    # AI Response
    result = get_ai_response(user_message)

    return {
        "reply": result["reply"],
        "recommendations": result["recommendations"],
        "end_of_conversation": False
    }