from fastapi import FastAPI

from database import models, engine
from api.routes import auth, posts, reaction, comments, topics


def create_app(db_engine=engine):
    models.Base.metadata.create_all(bind=db_engine)
    app = FastAPI()
    app.include_router(auth.router, prefix="/auth")
    app.include_router(posts.router)
    app.include_router(topics.router)
    app.include_router(reaction.router)
    app.include_router(comments.router)
    @app.get("/")
    def home():
        return {"message": "Welcome to the Piazza Project"}

    @app.get("/health", status_code=200)
    def healthcheck():
        return {"message": "running"}

    return app