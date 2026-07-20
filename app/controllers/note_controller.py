from sqlalchemy.orm import Session
from app.services.note_service import create_note, get_notes,update_note, delete_note
from app.services.note_service import upload_file_to_note

def create_note_controller(db: Session, user_id: int, data):
    return create_note(db, user_id, data.title, data.content)

def get_notes_controller(db, user_id, search=None, tag=None):
    return get_notes(db, user_id, search, tag)

def update_note_controller(db, user_id, note_id, data):
    return update_note(db, user_id, note_id, data)

def delete_note_controller(db, user_id, note_id):
    return delete_note(db, user_id, note_id)

def upload_file_controller(db, user_id, note_id, file):
    return upload_file_to_note(db, user_id, note_id, file)

def get_notes_controller(db, user_id, search=None, tag=None, page=1, limit=5):
    return get_notes(db, user_id, search, tag, page, limit)