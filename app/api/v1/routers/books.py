from fastapi import APIRouter, HTTPException, status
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

@router.get('/', response_model=list[SBook], status_code=200)
async def get_all_books(
    session: SessionDep
):
    all_books = await BooksRepository.get_all_books(session)
    return all_books

@router.get('/{id}', response_model=SBook, status_code=200)
async def get_book(
    session: SessionDep,
    id: int
):
    book = await BooksRepository.get_book(session, id=id)
    if book == None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Книга ID {id} не найдена'
        )
    return book

@router.put('/{id}', response_model=SBook, status_code=200)
async def update_book(
    session: SessionDep,
    id: int, 
    book: SBookAdd
):
    book = await BooksRepository.update_book(session, id=id, book=book)
    if book == None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Книга ID {id} не найдена'
        )
    return book

@router.delete('/{id}', status_code=204)
async def delete_book(
    session: SessionDep,
    id: int
):
    
    result = await BooksRepository.delete_book(session, id=id)
    if result == 'NotFound':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Книга ID {id} не найдена'
        )
    return
