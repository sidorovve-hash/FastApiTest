from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, MappedAsDataclass
from app.core.config import config

DATABASE_URL = f"postgresql+asyncpg://{config.db.user}:{config.db.password}@127.0.0.1:{config.db.port}/{config.db.name}"

#"postgresql+asyncpg://superuser:superpassword@127.0.0.1:5432/data"

engine = create_async_engine(DATABASE_URL)

new_session = async_sessionmaker(engine, expire_on_commit=False)

class Base(MappedAsDataclass, DeclarativeBase):
    pass

async def get_session():
    async with new_session() as session:
        yield session