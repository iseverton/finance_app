from fastapi import APIRouter, Depends
from .schemas import user_base,user_create
from sqlalchemy.orm import Session
from ..core.database import get_session
from .services import create_user

router = APIRouter(
    prefix="/auth"
)

@router.post("/register")
def register(request: user_create,session: Session = Depends(get_session) ):
    return create_user(request,session)