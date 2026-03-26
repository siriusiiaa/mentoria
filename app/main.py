from fastapi import FastAPI

from app.database import Base, engine
from app.routers import skills

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MentorIA", version="0.1.0")

app.include_router(skills.router)
