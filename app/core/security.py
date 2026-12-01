from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash
from app.core.config import settings

password_hash = PasswordHash.recommended()
# 密码加密
def hash_password(password:str)->str:
    return password_hash.hash(password)

# 密码验证
def verify_password(
    password,
    hashed_password
):
    return password_hash.verify(
        password,
        hashed_password
    )

# 创建JWT
def create_access_token(user_id:int):
    expire = datetime.now(timezone.utc)+timedelta(
        minutes=settings.access_token_expire_minutes
    )
    payload={
        "sub":str(user_id),
        "exp":expire
    }
    token =jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm
    )
    return token

# 验证JWT
def decode_access_token(token:str):
    payload=jwt.decode(
        token,
        settings.jwt_secret_key,
        algorithms=[settings.jwt_algorithm]
    )
    return payload