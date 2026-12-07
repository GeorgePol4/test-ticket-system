from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.src.api.routers import main_router
from app.src.database import setup_database, delete_database

app = FastAPI()
app.include_router(main_router)

@asynccontextmanager
async def lifespan(app: FastAPI):
    await setup_database()
    yield
    await delete_database()

app = FastAPI(lifespan=lifespan)
