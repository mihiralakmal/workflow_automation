from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models import User
from schemas import RegisterSchema, LoginSchema
from auth import hash_password, verify_password, create_token

router = APIRouter(
    prefix="/users",
    tags=["Users"]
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
# Register User
# ------------------------------------------
@router.post("/register")
def register(data: RegisterSchema, db: Session = Depends(get_db)):

    existing = db.query(User).filter(
        User.username == data.username
    ).first()

    if existing:
        raise HTTPException(400, "Username already exists")

    user = User(
        username=data.username,
        password=hash_password(data.password),
        role="staff"
    )

    db.add(user)
    db.commit()

    return {"message": "User created successfully"}



# ------------------------------------------
# Login User
# ------------------------------------------
@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):

    user = db.query(User).filter(
        User.username == data.username
    ).first()

    if not user:
        raise HTTPException(401, "Invalid username")

    if not verify_password(data.password, user.password):
        raise HTTPException(401, "Invalid password")

    token = create_token({
        "sub": user.username,
        "role": user.role
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }


