from pydantic import BaseModel
from datetime import date
from typing import Optional


class UserCreate(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str


class TaskCreate(BaseModel):
    title: str
    description:str
    due_date: date
    priority: str

class TaskUpdate(TaskCreate):
    pass

class TaskResponse(TaskCreate):
    id: int
    description:str
    due_date: date
    priority: str

    
