from datetime import datetime
from pydantic import BaseModel

class Note(BaseModel):
    Id: int
    Title: str
    Description: str
    CreatedAt: datetime = None
    UpdatedAt: datetime = None

def create(id: int,
           title: str = "Valid title",
           description: str = "Valid description",
           created_at: datetime = datetime.now(),
           updated_at: datetime = datetime.now()):
    return Note(Id=id, Title=title, Description=description, CreatedAt=created_at, UpdatedAt=updated_at)