from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlmodel import false
#from app.src.database import Base
class Base(DeclarativeBase):
    pass
class Tickets(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(primary_key=True)
    author: Mapped[str]
    performer: Mapped[str]
    title: Mapped[str]
    description: Mapped[str]
    status: Mapped[str] = mapped_column(default="open")
    created_at: Mapped[str] = mapped_column()
    updated_at: Mapped[str] = mapped_column()
    user_id: Mapped[int] = mapped_column(foreign_key="users.id")
