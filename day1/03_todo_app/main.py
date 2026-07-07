# main.py

from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, validator
import database

app = FastAPI(title="todo-app")

# CORS (개발용: 모든 origin 허용)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# BASE_DIR (main.py 기준)
BASE_DIR = Path(__file__).resolve().parent

# 정적 파일 제공 (절대 경로)
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


ALLOWED_PRIORITIES = {"high", "medium", "low"}


class TodoCreate(BaseModel):
    title: str
    priority: Optional[str] = "medium"

    @validator("priority")
    def check_priority(cls, v):
        if v is None:
            return "medium"
        if v not in ALLOWED_PRIORITIES:
            raise ValueError("invalid priority")
        return v


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    priority: Optional[str] = None

    @validator("priority")
    def check_priority(cls, v):
        if v is None:
            return v
        if v not in ALLOWED_PRIORITIES:
            raise ValueError("invalid priority")
        return v


@app.on_event("startup")
def on_startup():
    database.init_db()


@app.get("/")
def root():
    return FileResponse(str(BASE_DIR / "static" / "index.html"))


@app.get("/todos")
def get_todos():
    todos = database.get_all_todos()
    return {"todos": todos}


@app.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todo(payload: TodoCreate):
    title = payload.title.strip()
    if not title:
        raise HTTPException(status_code=400, detail="title is required")
    todo = database.add_todo(title, priority=payload.priority)
    return todo


@app.patch("/todos/{todo_id}")
def patch_todo(todo_id: int, payload: Optional[TodoUpdate] = None):
    # If no body or no fields provided => toggle done (backwards-compatible)
    if not payload or not payload.dict(exclude_none=True):
        updated = database.toggle_todo(todo_id)
        if not updated:
            raise HTTPException(status_code=404, detail="todo not found")
        return updated

    # Otherwise, update provided fields (title/priority)
    update_data = payload.dict(exclude_none=True)
    if "title" in update_data:
        update_data["title"] = update_data["title"].strip()
        if not update_data["title"]:
            raise HTTPException(status_code=400, detail="title is required")
    updated = database.update_todo(todo_id, title=update_data.get("title"), priority=update_data.get("priority"))
    if not updated:
        raise HTTPException(status_code=404, detail="todo not found")
    return updated


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    deleted = database.delete_todo(todo_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="todo not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

