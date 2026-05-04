from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    password = Column(String)
    role = Column(String, default="staff")


class WorkflowTask(Base):
    __tablename__ = "workflow_tasks"

    id = Column(Integer, primary_key=True)
    customer = Column(String)
    request_type = Column(String)
    message = Column(Text)
    priority = Column(String)
    department = Column(String)
    status = Column(String)
    ai_result = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)