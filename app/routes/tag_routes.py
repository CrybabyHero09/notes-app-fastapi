from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.tag_schema import TagCreate
from app.controllers.tag_controller import create_tag_controller, get_tags_controller
from app.db.database import get_db

router = APIRouter(prefix="/tags", tags=["Tags"])

@router.post("/")
def create_tag(data: TagCreate, db: Session = Depends(get_db)):
    return create_tag_controller(db, data)

@router.get("/")
def get_tags(db: Session = Depends(get_db)):
    return get_tags_controller(db)