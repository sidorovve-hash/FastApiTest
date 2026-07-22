from fastapi import APIRouter
from app.api.v1.schemas.books import SBookAdd, SBook

router = APIRouter(
    prefix="/books",
    tags=["Книги"]
)

@router.post('/', response_model=SBook)
def add_book(book: SBookAdd):
    pass

@router.get('/', response_model=list[SBook])
def add_book():
    pass

@router.put('/{id}', response_model=SBook)
def add_book(id: int):
    pass

@router.delete('/{id}')
def add_book(id: int):
    return {'status': 'ok'}
