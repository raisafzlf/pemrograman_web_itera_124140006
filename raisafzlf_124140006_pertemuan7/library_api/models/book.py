from sqlalchemy import Column, String, Float, Boolean, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Book(BaseModel):
    """Model untuk buku."""
    __tablename__ = 'books'

    title = Column(String(150), nullable=False, index=True)
    isbn = Column(String(20), unique=True, nullable=False)
    price = Column(Float, nullable=False)
    is_active = Column(Boolean, default=True)

    # Foreign key ke tabel authors
    author_id = Column(Integer, ForeignKey('authors.id'), nullable=False)

    # Banyak buku dimiliki satu penulis
    author = relationship('Author', back_populates='books')

    def __repr__(self):
        return f"<Book(title='{self.title}', isbn='{self.isbn}')>"