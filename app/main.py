from fastapi import FastAPI , Depends
from .core.database import get_session
from pydantic import BaseModel
from .users.user import User
from .users.router import router as user_router

app = FastAPI()

app.include_router(user_router)



