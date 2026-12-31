from pydantic import BaseModel

class ChatRequest(BaseModel):
    question: str


class MessageRequest(BaseModel):
    conversation_id: int
    question: str    