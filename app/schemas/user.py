from pydantic import BaseModel,ConfigDict,Field
class UserCreate(BaseModel):

    username:str=Field(min_length=2,max_length=50)
    email:str=Field(...,min_length=1,max_length=100)
    password:str=Field(min_length=8,max_length=128)

class UserOut(BaseModel):
    id:int
    username:str
    email:str
    is_active:bool
    model_config=ConfigDict(
        from_attributes=True
    )

from typing import TypeVar,Generic
from pydantic import BaseModel 

T =TypeVar("T")
# 前端统一返回
# {
#     "code": 0,
#     "message": "success",
#     "data": {
#         "id": 1,
#         "username": "张三"
#     }
# }
class APIResponse(BaseModel,Generic[T]):
    code:int=0
    message:str="success"
    data:T | None =None