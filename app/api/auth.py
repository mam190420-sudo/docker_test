from math import ceil
from fastapi import APIRouter,Depends,HTTPException,Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.schemas.user import UserCreate,UserOut,APIResponse
from app.schemas.auth import LoginIn,TokenOut

from app.models import User
from app.services.auth import AuthService

router_auth =APIRouter(
    prefix="/auth",
    tags=["认证管理"]
)

# 用户注册
@router_auth.post(
    "/register",
    response_model=APIResponse[UserOut]
)
async def register_user(
    data:UserCreate,
    db:AsyncSession=Depends(get_db)
):
    auth_service=AuthService(db)
    user = await auth_service.register(data=data)
    return APIResponse(
        data=UserOut.model_validate(user)
    )
# 用户登录
@router_auth.post(
    "/login",
    response_model=APIResponse[TokenOut]
)
async def login_user(
    data:LoginIn,
    db:AsyncSession=Depends(get_db)
):
    auth_service=AuthService(db)
    token_out = await auth_service.login(data=data)
    return APIResponse(
        data=TokenOut.model_validate(token_out)
    )