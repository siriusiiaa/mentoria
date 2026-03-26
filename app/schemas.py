from pydantic import BaseModel


class SkillOut(BaseModel):
    id: int
    name: str
    description: str | None = None
    category: str | None = None

    model_config = {"from_attributes": True}


class UserOut(BaseModel):
    id: int
    name: str
    email: str

    model_config = {"from_attributes": True}
