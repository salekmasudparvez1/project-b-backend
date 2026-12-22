
from uuid import UUID

from fastapi import HTTPException,status
from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from typing import Any, cast
from jose import jwt




from app.core.config import settings

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def match_password(password:str|None,password_hash:str|None):
    if password is None  or password_hash is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password or password hash is missing"
        )
    return cast(bool, cast(Any, bcrypt_context).verify(password, password_hash))

def hash_password(password:str)->str:
    hashed_password = cast(str, cast(Any, bcrypt_context).hash(password))
    if hashed_password :
        return hashed_password
    else :
        HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )
    return hashed_password
def create_access_token (user_id: int,role:str ,) -> str:
    payload: dict[str, Any] = {
        "sub" :user_id,
        "role" :role,
        "type" : "access",
        "iat" : datetime.now(timezone.utc),
        "exp" : datetime.now(timezone.utc) + timedelta(minutes=int(settings.ACCESS_TOKEN_EXPIRE_MINUTES.get_secret_value()))
        
    }
    access_token = jwt.encode(
        payload, 
        settings.JWT_ACCESS_TOKEN_SECRET.get_secret_value(), 
        algorithm=settings.JWT_ACCESS_TOKEN_ALGO.get_secret_value()
        )
    return access_token
def create_refresh_token(user_id: UUID, role: str) -> str:
    payload: dict[str, Any] = {
        "sub": user_id,
        "role": role,
        "type": "refresh",
        "iat": datetime.now(timezone.utc),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=int(settings.REFRESH_TOKEN_EXPIRE_MINUTES.get_secret_value()))
    }
    refresh_token = jwt.encode(
        payload, 
        settings.JWT_REFRESH_TOKEN_SECRET.get_secret_value(), 
        algorithm=settings.JWT_ACCESS_TOKEN_ALGO.get_secret_value()
        )
    return refresh_token







