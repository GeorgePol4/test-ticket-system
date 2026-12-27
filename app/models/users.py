from sqlalchemy.orm import Mapped, mapped_column
from sqlmodel import false, true
from app.models.base import Base

class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=False)
    email: Mapped[str] = mapped_column(unique=True)
    department: Mapped[str]
    position: Mapped[str]
    admin: Mapped[bool] = mapped_column(default=false)
