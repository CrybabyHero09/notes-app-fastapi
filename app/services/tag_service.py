from sqlalchemy.orm import Session
from app.db.models.tag import Tag

def create_tag(db: Session, name: str):
    existing = db.query(Tag).filter(Tag.name == name).first()
    
    if existing:
        return existing  # reuse existing tag
    
    tag = Tag(name=name)
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return tag


def get_all_tags(db: Session):
    return db.query(Tag).all()