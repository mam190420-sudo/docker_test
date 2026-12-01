from pydantic import BaseModel
from typing import Literal
class LoginIn(BaseModel):
    account:str
    password:str
    account_type:Literal["username","email"] | None =None
    
class TokenOut(BaseModel):
    access_token:str
    token_type:str="bearer"
    