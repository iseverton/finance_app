from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker
from app.models.base import Base
from app.users.user import User
from app.expenses.expense import Expense

DATABASE_URL = "postgresql+psycopg2://postgres:P%4055w0rd@localhost:5433/finance_db"

engine = create_engine(DATABASE_URL,echo=True)

Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

def get_session():
    with SessionLocal() as session:
        yield session