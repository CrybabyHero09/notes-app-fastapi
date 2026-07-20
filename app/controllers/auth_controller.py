from sqlalchemy.orm import Session
from app.services.auth_service import register_user, login_user

def register(db: Session, data):
    return register_user(db, data.email, data.password)

def login(db: Session, data):
    return login_user(db, data.email, data.password)