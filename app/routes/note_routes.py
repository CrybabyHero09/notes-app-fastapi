from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import Query


from app.schemas.note_schema import NoteCreate
from app.schemas.note_schema import NoteUpdate
from app.controllers.note_controller import create_note_controller, get_notes_controller, update_note_controller, delete_note_controller, upload_file_controller
from app.db.database import get_db
from app.core.dependencies import get_current_user
from typing import List
from app.services.note_service import add_tags_to_note
from fastapi import UploadFile, File

router = APIRouter(prefix="/notes", tags=["Notes"])

@router.post("/")
def create_note(data: NoteCreate,
                db: Session = Depends(get_db),
                user_id: int = Depends(get_current_user)):
    return create_note_controller(db, user_id, data)

@router.get("/")
def get_notes(
    search: str = Query(None),
    tag: str = Query(None),
    page: int = Query(1),
    limit: int = Query(5),
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user)
):
    return get_notes_controller(db, user_id, search, tag, page, limit)

@router.put("/{note_id}")
def update_note(note_id: int,
                data: NoteUpdate,
                db: Session = Depends(get_db),
                user_id: int = Depends(get_current_user)):
    
    result = update_note_controller(db, user_id, note_id, data)

    if result is None:
        return {"error": "Note not found"}
    if result == "unauthorized":
        return {"error": "Not allowed"}

    return result


@router.delete("/{note_id}")
def delete_note(note_id: int,
                db: Session = Depends(get_db),
                user_id: int = Depends(get_current_user)):
    
    result = delete_note_controller(db, user_id, note_id)

    if result is None:
        return {"error": "Note not found"}
    if result == "unauthorized":
        return {"error": "Not allowed"}

    return result

@router.post("/{note_id}/tags")
def add_tags(note_id: int,
             tag_names: List[str],
             db: Session = Depends(get_db),
             user_id: int = Depends(get_current_user)):
    return add_tags_to_note(db, user_id, note_id, tag_names)

@router.post("/{note_id}/upload")
def upload_file(note_id: int,
                file: UploadFile = File(...),
                db: Session = Depends(get_db),
                user_id: int = Depends(get_current_user)):

    return upload_file_controller(db, user_id, note_id, file)