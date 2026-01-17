from pydantic import BaseModel
from typing import Literal


class CreateTaskRequest(BaseModel):
    user_id: int
    title: str
    description: str
    priority: Literal["low", "medium", "high"]
    due_date: str


class UpdateTaskRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: Literal["low", "medium", "high"] | None = None
    due_date: str | None = None


class GetTasksByUserRequest(BaseModel):
    user_id: int
