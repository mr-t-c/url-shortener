from fastapi import FastAPI
from app.database import engine, Base
from app.models import url
from app.routes import url_routes

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(url_routes.router)