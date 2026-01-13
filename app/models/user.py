from sqlalchemy import ForeignKey, String, Integer, Float, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from datetime import datetime
from .base import Base
from .expense import Expense

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(30), nullable=False)
    base_currency: Mapped[str] = mapped_column(String(3), nullable=False)

    
    expenses: Mapped[list["Expense"]] = relationship(
        back_populates="user"
    )