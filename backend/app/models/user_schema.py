#refactor authentication logic into FastAPI Routes
from pydantic import BaseModel, EmailStr

class UserAuth(BaseModel):
    email: EmailStr

class PasswordReset(BaseModel):
    email: EmailStr