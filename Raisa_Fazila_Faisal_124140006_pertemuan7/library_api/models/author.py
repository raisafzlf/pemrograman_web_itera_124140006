from sqlalchemy import Column, String, Text
from sqlalchemy.orm import relationship
from .base import BaseModel


class Author(BaseModel):
    """Model untuk penulis."""
    __tablename__ = 'authors'

    name = Column(String(100), nullable=False, index=True)
    bio = Column(Text, nullable=True)

    # Satu penulis punya banyak buku
    books = relationship('Book', back_populates='author')

    def __repr__(self):
        return f"<Author(name='{self.name}')>"
        