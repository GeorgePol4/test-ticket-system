from typing import Annotated
from fastapi import Depends
from app.src.database import get_session
from sqlalchemy.ext.asyncio import AsyncSession

SessionDependency = Annotated[AsyncSession, Depends(get_session)]