from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.depends import get_db
from schemas.task import (
    CreateTaskRequest,
    UpdateTaskRequest,
    GetTasksByUserRequest,
)
from services.task import create_task, get_tasks_by_user, update_task, delete_task
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime

auth = OAuth2PasswordBearer(tokenUrl="/auth/signin")

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/")
def create_task_route(
    request: CreateTaskRequest,
    db: Session = Depends(get_db),
    token: str = Depends(auth),
):
    # Convert due_date from string to date object
    due_date = datetime.strptime(request.due_date, "%d-%m-%Y").date()
    task = create_task(
        db,
        request.user_id,
        request.title,
        request.description,
        request.priority,
        due_date,
    )
    if task:
        return {
            "message": "Task created successfully",
            "data": {
                "task_id": task.task_id,
                "user_id": task.user_id,
                "title": task.title,
                "description": task.description,
                "priority": task.priority,
                "due_date": task.due_date,
            },
        }
    return {"message": "Failed to create task"}


@router.get("/")
def get_tasks_by_user_route(
    request: GetTasksByUserRequest = Depends(),
    db: Session = Depends(get_db),
    token: str = Depends(auth),
):
    tasks = get_tasks_by_user(db, request.user_id)
    return {"message": "Tasks retrieved successfully", "data": tasks}


@router.put("/{task_id}")
def update_task_route(
    task_id: int,
    request: UpdateTaskRequest,
    db: Session = Depends(get_db),
    token: str = Depends(auth),
):
    task = update_task(db, task_id, request)
    if task:
        return {
            "message": "Task updated successfully",
            "data": {
                "task_id": task.task_id,
                "user_id": task.user_id,
                "title": task.title,
                "description": task.description,
                "priority": task.priority,
                "due_date": task.due_date,
            },
        }
    return {"message": "Failed to update task"}


@router.delete("/{task_id}")
def delete_task_route(
    task_id: int, db: Session = Depends(get_db), token: str = Depends(auth)
):
    success = delete_task(db, task_id)
    if success:
        return {"message": "Task deleted successfully"}
    return {"message": "Failed to delete task"}
