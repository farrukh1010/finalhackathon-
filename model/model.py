import email
from email import message
#from pydantic import BaseModel, EmailStr
from pydantic import BaseModel, EmailStr

from typing import Optional


    

class add_stuedent:
    name:str
    id:int
    email:str
    departement:str


class LoginUser(BaseModel):
    email: EmailStr
    password: str

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class ResetPasswordRequest(BaseModel):
    email: EmailStr
    new_password: str