from pydantic import BaseModel

class NoteCreate(BaseModel):
    title: str
    category: str
    content: str