# backend/schemas.py
from pydantic import BaseModel

class TodoCreateRequest(BaseModel):
    title: str

class TodoResponse(BaseModel):
    id: int
    title: str
    completed: bool
