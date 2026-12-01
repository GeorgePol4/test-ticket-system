from sqlalchemy.orm import DeclarativeBase, Mapped, declarative_base
from sqlmodel import false
from app.src.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=False)
    email: Mapped[str] = mapped_column(unique=True)
    department: Mapped[str]
    position: Mapped[str]
    admin: Mapped[bool] = mapped_column(default=false)