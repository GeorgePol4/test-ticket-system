from fastapi import APIRouter
from .ticket import router as ticket_router
from .user import router as user_router

main_router = APIRouter()
main_router.include_router(ticket_router, prefix="/api")
main_router.include_router(user_router, prefix="/api")