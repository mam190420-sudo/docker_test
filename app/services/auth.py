from sqlalchemy import select,or_
from fastapi import HTTPException
from app.models import User
from app.schemas.user import UserCreate
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.auth import LoginIn
from sqlalchemy.exc import IntegrityError
from app.core.security import hash_password,verify_password,create_access_token

class AuthService:
    def __init__(self,
        db:AsyncSession
    ):
        self.db=db
    # 用户注册
    async def register(
        self,
        data:UserCreate
    ):
        stmt =(
            select(User).where(
                or_(
                    User.username ==data.username,
                    User.email==data.email
                )
            )
        )
        exists = await self.db.scalar(stmt)
        if exists:
            raise HTTPException(
                status_code=409,
                detail="用户名或邮箱已经存在"
            )

        user=User(
            username=data.username,
            hashed_password=hash_password(data.password),
            email=data.email
        )
    
        self.db.add(user)
        try:
            await self.db.commit()

        except IntegrityError as exc:
            await self.db.rollback()
            if exc.orig.args and exc.orig.args[0]==1062:
                raise HTTPException(
                    status_code=409,
                    detail="用户名或邮箱已经存在"
                ) from exc
            raise
        await self.db.refresh(user)
        return user
    
    # 用户登录
    async def login(self,data:LoginIn):
        if data.account_type =="username":
            condition = User.username == data.account
        elif data.account_type =="email":
            condition = User.email == data.account
        else:
            condition =or_(
                    User.username==data.account,
                    User.email ==data.account
                    )
        stmt =(
            select(User)
            .where(
                condition
            )
            .limit(2)
        )
        users =(await self.db.scalars(stmt)).all() 
        if len(users) >1:
            raise HTTPException(status_code=400,detail="请指定用户名或邮箱登录")  
        user = users[0] if users else None   
        if not user:
            raise HTTPException(
                status_code=401,
                detail="账号或密码错误"
            )
        if not verify_password(data.password,user.hashed_password):
            raise HTTPException(
                status_code=401,
                detail="账号或密码错误"
            )
        if not user.is_active:
            raise HTTPException(
                status_code=403,
                detail="账号已被禁用"
            )
        
        token =create_access_token(user.id)
        return {
            "access_token":token,
            "token_type":"bearer"
        }


        