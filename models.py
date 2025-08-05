from pydantic import BaseModel
from typing import Optional

class Book(BaseModel):
    title: str
    id:int
    author: str
    description: Optional[str] = None