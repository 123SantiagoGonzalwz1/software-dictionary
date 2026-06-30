from sqlalchemy import Column, Integer, String, Text
from app.core.database import Base

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(255), nullable=False)

    category = Column(String, nullable=False)
    
    tags = Column(String)

    content = Column(Text, nullable=False)