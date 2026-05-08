from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ChatMessage(BaseModel):
    role: str = Field(..., pattern="^(user|assistant|system)$")
    content: str

class ChatRequest(BaseModel):
    message: str
    history: Optional[List[ChatMessage]] = []
    conversation_id: Optional[str] = None

class RecipeResponse(BaseModel):
    title: str
    ingredients: List[str]
    instructions: List[str]
    cook_time: Optional[str] = None

class ChatResponse(BaseModel):
    id: str
    role: str = "assistant"
    content: str
    recipe: Optional[RecipeResponse] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
