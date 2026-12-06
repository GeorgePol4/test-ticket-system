from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

engine = create_async_engine("sqlite+aiosqlite:///ticket-system.db")

new_session = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_session(): #сессия для работы с бд
    async with new_session() as session:
        yield session #возвращает сессию при запросе

async def setup_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)