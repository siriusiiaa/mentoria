from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.schemas import SkillOut

router = APIRouter(prefix="/users", tags=["skills"])


@router.get("/{user_id}/skills", response_model=list[SkillOut])
def list_user_skills(user_id: int, db: Session = Depends(get_db)):
    """Return all skills associated with the given user."""
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user.skills
