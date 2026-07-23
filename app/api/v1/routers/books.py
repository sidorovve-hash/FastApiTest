from fastapi import APIRouter
from app.api.v1.schemas.books import SBookAdd, SBook
from app.api.deps import SessionDep
from app.repositories.books import BooksRepository

router = APIRouter(
    prefix="/books",
    tags=["Книги"]
)

@router.post('/', response_model=SBook, status_code=201)
async def add_book(
    session: SessionDep,
    book: SBookAdd
):
    book = await BooksRepository.add_book(session, book=book)
    return book

@router.get('/', response_model=list[SBook])
async def get_all_books(
    session: SessionDep
):
    all_books = await BooksRepository.get_all_books(session)
    return all_books

@router.get('/{id}', response_model=SBook)
async def get_book(
    session: SessionDep,
    id: int
):
    book = await BooksRepository.get_book(session, id=id)
    return book

@router.put('/{id}', response_model=SBook)
async def update_book(
    session: SessionDep,
    id: int, 
    book: SBookAdd
):
    book = await BooksRepository.update_book(session, id=id, book=book)
    return book

@router.delete('/{id}', status_code=204)
async def delete_book(
    session: SessionDep,
    id: int
):
    await BooksRepository.delete_book(session, id=id)
    return
