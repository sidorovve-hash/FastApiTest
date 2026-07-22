from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.books import BooksModel
from app.api.v1.schemas.books import SBookAdd

class BooksRepository:
    @classmethod
    async def get_book(cls, session: AsyncSession, *, id: int):
        pass

    @classmethod
    async def add_book(cls, session: AsyncSession, *, book: SBookAdd):
        pass

    @classmethod
    async def get_all_books(cls, session):
        pass

    @classmethod
    async def update_book(cls, session, *, book: SBookAdd):
        pass

    @classmethod
    async def delete_book(cls, session, *, id: int):
        pass