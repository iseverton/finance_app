from .schemas import user_base,user_create
from sqlalchemy.orm import Session
from .user import User

def create_user(request: user_create,session: Session) -> user_base:
   
    model = User(
        full_name=request.full_name,
        email=request.email,
        password=request.password,
        base_currency=request.base_currency.upper()
    )

    session.add(model)
    session.commit()
    session.refresh(model)

    return user_base(
        id=model.id,
        full_name=model.full_name,
        email=model.email,
        base_currency=model.base_currency
    )