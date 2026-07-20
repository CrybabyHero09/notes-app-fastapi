from app.services.tag_service import create_tag, get_all_tags

def create_tag_controller(db, data):
    return create_tag(db, data.name)

def get_tags_controller(db):
    return get_all_tags(db)