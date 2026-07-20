from fastapi import FastAPI
from app.routes.auth_routes import router as auth_router
from app.routes.note_routes import router as note_router
from app.routes.tag_routes import router as tag_router
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import engine, Base

# Import models (IMPORTANT)
from app.db.models import user, note, tag, note_tag

app = FastAPI()
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables
Base.metadata.create_all(bind=engine)

# Register routes
app.include_router(auth_router)

app.include_router(note_router)

app.include_router(tag_router)