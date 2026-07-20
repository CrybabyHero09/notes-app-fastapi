from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.user_schema import UserCreate, UserLogin
from app.controllers.auth_controller import register, login
from app.db.database import get_db
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.get("/me")
def get_me(user_id: int = Depends(get_current_user)):
    return {"user_id": user_id}

@router.post("/register")
def register_user(data: UserCreate, db: Session = Depends(get_db)):
    return register(db, data)

@router.post("/login")
def login_user(data: UserLogin, db: Session = Depends(get_db)):
    token = login(db, data)
    if not token:
        return {"error": "Invalid credentials"}
    return {"access_token": token}