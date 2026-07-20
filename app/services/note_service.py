from sqlalchemy.orm import Session
from app.db.models.note import Note
from app.db.models.tag import Tag
from sqlalchemy import or_
from app.utils.file_upload import save_file

def create_note(db: Session, user_id: int, title: str, content: str):
    note = Note(title=title, content=content, user_id=user_id)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note

def get_notes(db: Session, user_id: int, search=None, tag=None, page=1, limit=5):
    query = db.query(Note).filter(Note.user_id == user_id)

    if search:
        query = query.filter(
            or_(
                Note.title.ilike(f"%{search}%"),
                Note.content.ilike(f"%{search}%")
            )
        )

    if tag:
        query = query.join(Note.tags).filter(Tag.name == tag)

    # 🔥 Pagination
    offset = (page - 1) * limit
    return query.offset(offset).limit(limit).all()

def update_note(db: Session, user_id: int, note_id: int, data):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        return None

    # 🔥 Ownership check
    if note.user_id != user_id:
        return "unauthorized"

    if data.title:
        note.title = data.title
    if data.content:
        note.content = data.content

    db.commit()
    db.refresh(note)
    return note


def delete_note(db: Session, user_id: int, note_id: int):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        return None

    # 🔥 Ownership check
    if note.user_id != user_id:
        return "unauthorized"

    db.delete(note)
    db.commit()
    return {"message": "Note deleted"}

def add_tags_to_note(db: Session, user_id: int, note_id: int, tag_names: list):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        return None

    if note.user_id != user_id:
        return "unauthorized"

    tags = []

    for name in tag_names:
        tag = db.query(Tag).filter(Tag.name == name).first()
        
        if not tag:
            tag = Tag(name=name)
            db.add(tag)
            db.commit()
            db.refresh(tag)

        tags.append(tag)

    note.tags = tags
    db.commit()
    db.refresh(note)
    return note

def upload_file_to_note(db, user_id, note_id, file):
    note = db.query(Note).filter(Note.id == note_id).first()

    if not note:
        return None

    if note.user_id != user_id:
        return "unauthorized"

    file_path = save_file(file)

    note.file_path = file_path
    db.commit()
    db.refresh(note)

    return note