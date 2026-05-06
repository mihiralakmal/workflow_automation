from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session

from database import SessionLocal
from models import WorkflowTask
from schemas import TaskSchema
from claude_service import analyze_request

router = APIRouter(
    prefix="/workflow",
    tags=["Workflow"]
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
# Background Email Notification
# ------------------------------------------
def send_notification(customer):
    print(f"Notification sent to {customer}")


# ------------------------------------------
# Submit Task
# ------------------------------------------
@router.post("/submit")
def submit_task(
    data: TaskSchema,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    ai_result = analyze_request(
        data.customer,
        data.request_type,
        data.message
    )

    task = WorkflowTask(
        customer=data.customer,
        request_type=data.request_type,
        message=data.message,
        priority="Auto",
        department="AI Decision",
        status="Completed",
        ai_result=ai_result
    )

    db.add(task)
    db.commit()

    background_tasks.add_task(
        send_notification,
        data.customer
    )

    return {
        "message": "Task processed successfully",
        "ai_result": ai_result
    }


# ------------------------------------------
# Get All Tasks
# ------------------------------------------
@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):

    tasks = db.query(WorkflowTask).all()

    return tasks


# ------------------------------------------
# Get Single Task
# ------------------------------------------
@router.get("/task/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):

    task = db.query(WorkflowTask).filter(
        WorkflowTask.id == task_id
    ).first()

    if not task:
        return {"message": "Task not found"}

    return task


# ------------------------------------------
# Update Status
# ------------------------------------------
@router.put("/task/{task_id}/status")
def update_status(
    task_id: int,
    status: str,
    db: Session = Depends(get_db)
):

    task = db.query(WorkflowTask).filter(
        WorkflowTask.id == task_id
    ).first()

    if not task:
        return {"message": "Task not found"}

    task.status = status
    db.commit()

    return {"message": "Status updated"}