from fastapi import FastAPI
from app.config import get_settings
from app.database import DatabaseManager

settings = get_settings()

app = FastAPI(
    title = settings.app_name,
    version = settings.app_version,
)

@app.on_event("startup")
def on_startup():
    db = DatabaseManager()
    db.create_tables()

@app.get("/")
def root():
    return{
        "app":settings.app_name,
        "version": settings.app_version,
        "status": "running",
    }