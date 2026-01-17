from database.db import Base
from sqlalchemy import Column, Integer, String, Text, ForeignKey, Date


class Tasks(Base):
    __tablename__ = "tasks"

    task_id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(String, nullable=False)
    due_date = Column(Date, nullable=True)
