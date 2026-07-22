from fastapi import FastAPI
from app.api.v1.routers.books import router
from contextlib import asynccontextmanager
from app.db.database import engine, Base
from app.models.books import BooksModel

@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- КОД ПРИ СТАРТЕ ---
    # Мы обращаемся к движку и просим создать все таблицы
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    print("База данных готова к работе")
    
    yield  # Разделяет старт и выключение
    
    # --- КОД ПРИ ВЫКЛЮЧЕНИИ ---
    print("Выключение сервера")

app = FastAPI(lifespan=lifespan)
app.include_router(router)