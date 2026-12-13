from contextlib import asynccontextmanager
from sqlalchemy import false, true
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.models.base import Base
from app.models.tickets import Tickets
from app.models.users import Users

engine = create_async_engine("sqlite+aiosqlite:///ticket-system.db")

new_session = async_sessionmaker(engine, expire_on_commit=False)


async def get_session(): #сессия для работы с бд
    async with new_session() as session:
        yield session #возвращает сессию при запросе

async def setup_database():
    print("setup_database: start")
    async with engine.begin() as conn: #using engine.begin() to create a connection and start a transaction
        await conn.run_sync(Base.metadata.create_all)
    # начальные данные
    async with new_session() as session:
        session.add_all([
            Users(name="Георгий", email="georgiy@example.com", department="IT", position="Developer", admin=True),
            Users(name="Алексей", email="aleksey@example.com", department="HR", position="Manager", admin=False),
            Users(name="Мария", email="maria@example.com", department="Finance", position="Accountant", admin=False),
            Users(name="Иван", email="ivan@example.com", department="IT", position="Analyst", admin=False),
        ])
        await session.commit()

async def delete_database():
    print("delete_database: start")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)