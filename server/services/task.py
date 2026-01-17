from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import date

from models.task import Tasks


def create_task(
    db: Session,
    user_id: int,
    title: str,
    description: Optional[str],
    priority: str,
    due_date: Optional[date],
):
    task = Tasks(
        user_id=user_id,
        title=title,
        description=description,
        priority=priority,
        due_date=due_date,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_tasks_by_user(db: Session, user_id: int):
    return db.query(Tasks).filter(Tasks.user_id == user_id).all()


def update_task(
    db: Session,
    task_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    priority: Optional[str] = None,
    due_date: Optional[date] = None,
):

    task = db.query(Tasks).filter(Tasks.task_id == task_id).first()

    if not task:
        return None

    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if priority is not None:
        task.priority = priority
    if due_date is not None:
        task.due_date = due_date

    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int):
    task = db.query(Tasks).filter(Tasks.task_id == task_id).first()

    if not task:
        return None

    db.delete(task)
    db.commit()
    return task
