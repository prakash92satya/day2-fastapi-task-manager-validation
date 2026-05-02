from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional


# ✅ Reusable Base Class
class BaseSchema(BaseModel):
    class Config:
        from_attributes = True


# ✅ Base Task Schema
class TaskBase(BaseSchema):
    title: str = Field(..., min_length=3, max_length=100, example="Learn FastAPI")
    description: Optional[str] = Field(None, max_length=300)
    deadline: datetime = Field(..., example="2026-12-31T10:00:00")


# ✅ Create Schema
class TaskCreate(TaskBase):

    @field_validator("deadline")
    def validate_deadline(cls, value):
        if value <= datetime.now():
            raise ValueError("Deadline must be in the future")
        return value


# ✅ Update Schema
class TaskUpdate(BaseSchema):
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    completed: Optional[bool] = None

    @field_validator("deadline")
    def validate_deadline(cls, value):
        if value and value <= datetime.now():
            raise ValueError("Deadline must be in the future")
        return value


# ✅ Response Schema
class TaskResponse(TaskBase):
    id: int
    completed: bool