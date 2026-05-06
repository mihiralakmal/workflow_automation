from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import SessionLocal
from models import WorkflowTask

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# ------------------------------------------
# DB Dependency
# ------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ------------------------------------------
# Summary Report
# ------------------------------------------
@router.get("/summary")
def summary(db: Session = Depends(get_db)):

    total = db.query(WorkflowTask).count()

    completed = db.query(WorkflowTask).filter(
        WorkflowTask.status == "Completed"
    ).count()

    pending = db.query(WorkflowTask).filter(
        WorkflowTask.status == "Pending"
    ).count()

    return {
        "total_tasks": total,
        "completed": completed,
        "pending": pending
    }



# ------------------------------------------
# Request Type Analytics
# ------------------------------------------
@router.get("/request-types")
def request_types(db: Session = Depends(get_db)):

    data = db.query(
        WorkflowTask.request_type,
        func.count(WorkflowTask.id)
    ).group_by(
        WorkflowTask.request_type
    ).all()

    return data



# ------------------------------------------
# Priority Analytics
# ------------------------------------------
@router.get("/priority")
def priority_report(db: Session = Depends(get_db)):

    data = db.query(
        WorkflowTask.priority,
        func.count(WorkflowTask.id)
    ).group_by(
        WorkflowTask.priority
    ).all()

    return data