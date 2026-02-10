from typing import Optional
from pydantic import BaseModel
from datetime import datetime

# Shared properties
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: Optional[str] = "pending"

# Properties to receive on creation
class TodoCreate(TodoBase):
    pass

# Properties to receive on update
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

# Properties to return to client
class Todo(TodoBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
