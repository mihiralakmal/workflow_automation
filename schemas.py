from pydantic import BaseModel

class RegisterSchema(BaseModel):
    username: str
    password: str

class LoginSchema(BaseModel):
    username: str
    password: str

class TaskSchema(BaseModel):
    customer: str
    request_type: str
    message: str
