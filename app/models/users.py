import sqlalchemy.orm
from sqlmodel import false
from app.src.database import Base


class User(Base):
    __tablename__ = "users"

    id: sqlalchemy.orm.Mapped[int] = mapped_column(primary_key=True)
    username: sqlalchemy.orm.Mapped[str] = mapped_column(unique=False)
    email: sqlalchemy.orm.Mapped[str] = mapped_column(unique=True)
    department: sqlalchemy.orm.Mapped[str]
    position: sqlalchemy.orm.Mapped[str]
    admin: sqlalchemy.orm.Mapped[bool] = mapped_column(default=false)