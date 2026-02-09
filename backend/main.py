# backend/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List

from .models import Todo
from .schemas import TodoCreateRequest, TodoResponse
from .data import todos

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "FastAPI is running 🎉"}

@app.get("/todos", response_model=List[TodoResponse])
def get_todos():
    return todos

@app.post("/todos", response_model=TodoResponse)
def create_todo(todo_request: TodoCreateRequest):
    new_todo = Todo(
        id=len(todos) + 1,
        title=todo_request.title
    )
    todos.append(new_todo)
    return new_todo

@app.put("/todos/{todo_id}/toggle", response_model=TodoResponse)
def toggle_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            todo.completed = not todo.completed
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            todos.remove(todo)
            return {"message": "Todo deleted"}
    raise HTTPException(status_code=404, detail="Todo not found")
