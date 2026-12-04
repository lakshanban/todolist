from pydantic import BaseModel, Field
from typing import Optional


class TodoCreate(BaseModel):
  title: str = Field(min_length=1, max_length=100)
  description: Optional[str] = None

class TodoUpdate(BaseModel):
  title: str = Field(min_length=1, max_length=100)
  description: Optional[str] = None
  completed: bool = False

class TodoResponse(BaseModel):
  id: int
  title: str
  description: Optional[str]
  completed: bool

