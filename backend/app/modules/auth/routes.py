
from datetime import datetime, timedelta, timezone
from typing import Annotated, cast

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from app.core.config import settings
from app.modules.auth import models
from app.db.deps import db_dependency, user_dependency
from app.modules.auth.services import authenticate_user, create_user
from app.modules.auth.shcema import UserCreateSchema, UserLoginSchema
from app.modules.auth.utils import  create_refresh_token
from app.modules.auth.services import set_refresh_cookie
auth_router = APIRouter()


@auth_router.get('/')
def get_all_user(db:db_dependency,user:user_dependency):
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return db.query(models.Users).all()

@auth_router.post('/login')
def login_user(db:db_dependency, request:Request, response: Response, form_data:Annotated[UserLoginSchema,Depends()]):
    
    user = cast(models.Users, authenticate_user(username_email_identifier=form_data.username_email_identifier,type=form_data.type,password=form_data.password,db=db))
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    ip_address = str(request.client.host if request.client else None)
    user_agent = str(request.headers.get('user-agent') if request.headers.get('user-agent') else None)
    refresh_token = create_refresh_token(user_id=user.id, role=user.global_role,)
    access_token = create_refresh_token(user_id=user.id, role=user.global_role,)
    
    session_data = models.UserSessions(
        user_id=user.id,
        ip_address=ip_address,
        user_agent=user_agent,
        expires_at=datetime.now(timezone.utc) + timedelta(minutes=int(settings.REFRESH_TOKEN_EXPIRE_MINUTES.get_secret_value())),
        is_revoked=False,
        created_at=datetime.now(timezone.utc),
        refresh_token_hash=refresh_token,
    )
    db.add(session_data)
    db.commit()
    
    set_refresh_cookie(response=response,token=refresh_token, max_age=int(settings.REFRESH_TOKEN_EXPIRE_MINUTES.get_secret_value()) * 60)
    return {
        
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": (settings.ACCESS_TOKEN_EXPIRE_MINUTES.get_secret_value()) * 60,
    }
    
@auth_router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(
    db: db_dependency,
    user_data: Annotated[
        UserCreateSchema,
        Depends()
    ],
):
    user = create_user(
        db=db,
        user_data=user_data,
    )

    return {
        "message": "Registration successful",
        "user_id": str(user.id),
        "email": user.email,
    }