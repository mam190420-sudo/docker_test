from typing import Annotated
from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer
import jwt
from app.database.session import get_db
from app.models import User
from app.core.security import decode_access_token
from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy import select


security =HTTPBearer(auto_error=False)
async def get_current_user(
    credentials=Depends(security),
    db:AsyncSession=Depends(get_db)
):
    if credentials is None:
        raise HTTPException(
            status_code=400,
            detail="请先登录"
        )
    token =credentials.credentials
    try:
        payload=decode_access_token(token)
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError,KeyError,TypeError,ValueError):
        raise HTTPException(
            status_code=401,
            detail="Token 无效或已过期"
        )
    stmt =(
        select(User)
        .where(User.id==user_id)
    )
    user = await db.scalar(stmt)
    if user is None or not user.is_active:
        raise HTTPException(
            status_code=401,
            detail="用户不存在或已被禁用"
        )
    return user
    