from fastapi import  HTTPException, Response, status
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.modules.auth import models
from app.modules.auth.shcema import UserCreateSchema
from app.modules.auth.utils import  hash_password, match_password  
from app.core.config import settings

def authenticate_user (username_email_identifier:str,type:str,password:str ,db:Session)-> bool | models.Users:
    if type == "email":
        existing_user = db.query(models.Users).filter(models.Users.email == username_email_identifier).first()
        if not existing_user:
            return False
        if match_password(password,existing_user.password_hash):
            return existing_user
    else:
        existing_user = db.query(models.Users).filter(models.Users.username == username_email_identifier).first()
    if not existing_user:
        return False
    if match_password(password,existing_user.password_hash):
        return existing_user
    return False

def create_user(db: Session, user_data: UserCreateSchema) -> models.Users:

    try:
        
        existing_user = db.query(models.Users).filter(
            models.Users.email == user_data.email
        ).first()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )

        # Hash password
        password_hash = hash_password(user_data.password)

        # Create user instance
        new_user = models.Users(
            email=user_data.email.lower().strip(),
            password_hash=password_hash,
            full_name=user_data.full_name,
            phone=user_data.phone,
        )

        # Database transaction
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    except HTTPException:
        raise

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email or another unique field already exists",
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error occurred",
        )

def set_refresh_cookie(response: Response, token: str, max_age:int)-> None:
    response.set_cookie(
        key=settings.REFRESH_COOKIE_NAME.get_secret_value(),
        value=token,
        httponly=True,
        secure=settings.ENVIRONMENT != "development",
        max_age=max_age,
        expires=max_age,
        samesite="lax",
    )
