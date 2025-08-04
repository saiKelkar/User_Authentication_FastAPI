from fastapi import FastAPI
from .routes import auth_routes
from . import models, database

app = FastAPI()

models.Base.metadata.create_all(bind=database.engine)

@app.get("/")
def root():
    return { "message": "API is running!" }

app.include_router(auth_routes.router)