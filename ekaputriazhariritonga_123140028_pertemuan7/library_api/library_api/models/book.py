from sqlalchemy import Column, String, Integer, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Book(BaseModel):
    __tablename__ = 'books'

    title = Column(String(150), nullable=False, index=True)
    author = Column(String(100), nullable=False)
    isbn = Column(String(20), unique=True, nullable=False)
    published_year = Column(Integer, nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)

    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
    category = relationship('Category', back_populates='books')

    def __repr__(self):
        return f"<Book(title='{self.title}', isbn='{self.isbn}')>"
