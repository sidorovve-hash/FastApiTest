from fastapi import FastAPI
import sys, asyncio

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

from app.api.v1.routers.books import router
from contextlib import asynccontextmanager
from app.db.database import engine, Base
from app.models.books import BooksModel

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    print("База данных готова к работе")
    
    yield
    
    print("Выключение сервера")

app = FastAPI(lifespan=lifespan)
app.include_router(router)