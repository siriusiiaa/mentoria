"""Populate the database with sample data for development."""
from app.database import SessionLocal, Base, engine
from app.models import User, Skill

Base.metadata.create_all(bind=engine)

db = SessionLocal()

skills = [
    Skill(name="Python", description="Python programming language", category="Backend"),
    Skill(name="FastAPI", description="Modern Python web framework", category="Backend"),
    Skill(name="SQL", description="Structured Query Language", category="Database"),
    Skill(name="React", description="JavaScript UI library", category="Frontend"),
]

user = User(name="Ana García", email="ana@mentoria.dev", skills=skills[:3])

db.add_all(skills)
db.add(user)
db.commit()
db.refresh(user)

print(f"Created user: {user.name} (id={user.id})")
print(f"Skills: {[s.name for s in user.skills]}")

db.close()
