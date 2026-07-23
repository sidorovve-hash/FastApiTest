from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.books import BooksModel
from app.api.v1.schemas.books import SBookAdd

class BooksRepository:
    @classmethod
    async def get_book(cls, session: AsyncSession, *, id: int):
        query = select(BooksModel).where(BooksModel.id==id)
        result = await session.execute(query)
        book = result.scalars().one_or_none()
        return book


    @classmethod
    async def add_book(cls, session: AsyncSession, *, book: SBookAdd):
        new_book = BooksModel(**book.model_dump())
        session.add(new_book)
        await session.flush()
        await session.commit()
        await session.refresh(new_book)
        return new_book

    @classmethod
    async def get_all_books(cls, session: AsyncSession):
        query = select(BooksModel)
        result = await session.execute(query)
        books = result.scalars().all()
        return books

    @classmethod
    async def update_book(cls, session: AsyncSession, *, id: int, book: SBookAdd):
        book_dct = book.model_dump()
        query = update(BooksModel).where(BooksModel.id==id).values(**book_dct)
        await session.execute(query)
        await session.commit()
        updated_book = await cls.get_book(session, id=id)
        return updated_book

    @classmethod
    async def delete_book(cls, session: AsyncSession, *, id: int):
        if await cls.get_book(session, id=id) == None:
            return 'NotFound'
        stmt = delete(BooksModel).where(BooksModel.id==id)
        await session.execute(stmt)
        await session.commit()