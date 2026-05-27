from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.database import Base, engine
from app.routes.notes_routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.mount(
    "/static", 
    StaticFiles(directory="app/static"), 
    name="static"
)

app.include_router(router)