from pydantic import BaseModel, EmailStr, Field

class user_base(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    base_currency: str

class user_create(BaseModel):
    full_name: str = Field(min_length=10)
    email: EmailStr
    base_currency: str = Field(min_length=3 , max_length=3)
    password : str = Field(min_length=3 , max_length=30)


