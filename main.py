from fastapi import FastAPI
from database import Base, engine

from routers.users import router as user_router
from routers.workflow import router as workflow_router
from routers.reports import router as reports_router

app = FastAPI(title="Aviyana AI Workflow")


Base.metadata.create_all(bind=engine)

app.include_router(user_router)
app.include_router(workflow_router)
app.include_router(reports_router)
