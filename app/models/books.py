from app.db.database import Base
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.orm import Mapped, mapped_column

class BooksModel(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    title: Mapped[str]
    author: Mapped[str]
    year: Mapped[int]
    pages: Mapped[int]
    is_read: Mapped[bool] = mapped_column(default=False)