from pydantic import BaseModel, EmailStr

class UserSignup(BaseModel):
    full_name: str
    email: EmailStr
    password: str

class UserSignin(BaseModel):
    email: EmailStr
    password: str