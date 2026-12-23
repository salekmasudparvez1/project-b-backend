
from datetime import datetime, timedelta, timezone
from typing import Annotated, cast

from fastapi import APIRouter, Body, Depends, HTTPException, Path, Request, Response, status
from app.core.config import settings
from app.modules.auth import models
from app.db.deps import db_dependency, user_dependency
from app.modules.auth.services import authenticate_user, create_user
from app.modules.auth.shcema import TokenResponse, UserCreateSchema, UserLoginSchema , UserProfileUpdateSchema, UserUpdateSchema
from app.modules.auth.utils import create_access_token, create_refresh_token, hash_password
from app.modules.auth.services import set_refresh_cookie
from uuid import UUID
auth_router = APIRouter()


@auth_router.get('/')
def get_all_user(
    db: db_dependency,
    _user: user_dependency,
) -> list[dict[str, str | bool | None]]:
    if not _user.get("user_id") or not _user.get("role"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if _user.get("role") != "PLATFORM_ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions",
            headers={"WWW-Authenticate": "Bearer"},
        )
    users = db.query(models.Users).all()
    return [
        {
            "id": str(item.id),
            "email": item.email,
            "full_name": item.full_name,
            "username": item.username,
            "global_role": item.global_role,
            "is_active": item.is_active,
        }
        for item in users
    ]


@auth_router.post('/login', response_model=TokenResponse)
def login_user(
    db: db_dependency,
    request: Request,
    response: Response,
    form_data: Annotated[UserLoginSchema, Depends(UserLoginSchema.as_form)],
) -> TokenResponse:
    
    login_type = (
        "email"
        if "@" in form_data.username_email_identifier
        else "username"
    )

    user = cast(
        models.Users,
        authenticate_user(
            username_email_identifier=form_data.username_email_identifier,
            type=login_type,
            password=form_data.password,
            db=db,
        ),
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    ip_address = str(request.client.host if request.client else None)
    user_agent = str(request.headers.get('user-agent') if request.headers.get('user-agent') else None)
    refresh_token = create_refresh_token(user_id=user.id, role=user.global_role,)
    access_token = create_access_token(user_id=user.id, role=user.global_role,)
    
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
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=int(settings.ACCESS_TOKEN_EXPIRE_MINUTES.get_secret_value()) * 60,
    )
    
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


@auth_router.post("/logout", status_code=status.HTTP_200_OK)
def logout_user(
    db: db_dependency,
    request: Request,
    response: Response,
    _user: user_dependency,
):
    if not _user.get("user_id") or not _user.get("role"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    refresh_token = request.cookies.get(settings.REFRESH_COOKIE_NAME.get_secret_value())
    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Session not found",
        )

    session = db.query(models.UserSessions).filter_by(
        user_id=_user["user_id"],
        refresh_token_hash=refresh_token,
        is_revoked=False
    ).first()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Session not found or already revoked",
        )

    session.is_revoked = True
    db.commit()

    response.delete_cookie(key=settings.REFRESH_COOKIE_NAME.get_secret_value())

    return HTTPException(
        status_code=status.HTTP_200_OK,
        detail="Logout successful",
    )
    
@auth_router.post("/refresh")
def refresh_token(
    db: db_dependency,
    request: Request,
    response: Response,
):
    refresh_token = request.cookies.get(settings.REFRESH_COOKIE_NAME.get_secret_value())
    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token missing",
            headers={"WWW-Authenticate": "Bearer"},
        )

    session = db.query(models.UserSessions).filter_by(
        refresh_token_hash=refresh_token,
        is_revoked=False
    ).first()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or revoked refresh token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(user_id=session.user_id, role=session.user.global_role)
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=int(settings.ACCESS_TOKEN_EXPIRE_MINUTES.get_secret_value()) * 60,
    )
@auth_router.get("/me")
def get_current_user(
    _user: user_dependency,
    db: db_dependency,
)-> dict[str, str | bool | None]:
    if not _user.get("user_id") or not _user.get("role"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user = db.query(models.Users).filter_by(id=_user["user_id"]).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return {
        "id": str(user.id),
        "email": user.email,
        "full_name": user.full_name,
        "username": user.username,
        "is_active": user.is_active,
    }

@auth_router.patch("/update-profile/{user_id}")
def update_user_profile(
    _user: user_dependency,
    db: db_dependency,
    user_id: Annotated[UUID, Path(..., description="The UUID of the user to update")],
    user_data: UserProfileUpdateSchema,  # Reads from JSON body, not query params
) -> dict[str, str | None]:
     
    role = _user.get("role")
    if not user_id or not role:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = (
        db.query(models.Users)
        .filter(
            models.Users.id == user_id,
            models.Users.is_active.is_(True),
            models.Users.deleted_at.is_(None),
        )
        .first()
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    # Apply only the fields the client actually sent in the JSON body
    updates = user_data.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields provided to update",
        )

    if "full_name" in updates:
        user.full_name = updates["full_name"]
    if "phone" in updates:
        user.phone = updates["phone"]
    if "password" in updates and updates["password"]:
        user.password_hash = hash_password(updates["password"])


    db.commit()
    db.refresh(user)

    return {
        "message": "User updated successfully",
        "user_id": str(user.id),
        "email": user.email,
        "full_name": user.full_name,
        "phone": user.phone,
    }

@auth_router.patch("/update/{user_id}")
def update_user(
    _user: user_dependency,
    target_user_id: Annotated[UUID, Path(..., description="The UUID of the user to update")],
    db: db_dependency,
    user_data:Annotated[UserUpdateSchema, Body()],  # Reads from JSON body, not query params
) -> dict[str, str | None]:
    user_id = _user.get("user_id")
    role = _user.get("role")
    if role != "PLATFORM_ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions for update",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user_id or not role:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = (
        db.query(models.Users)
        .filter(
            models.Users.id == target_user_id,
            models.Users.deleted_at.is_(None),
        )
        .first()
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    # Apply only the fields the client actually sent in the JSON body
    updates = user_data.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields provided to update",
        )

    if "full_name" in updates:
        user.full_name = updates["full_name"]
    if "phone" in updates:
        user.phone = updates["phone"]
    if "password" in updates and updates["password"]:
        user.password_hash = hash_password(updates["password"])
    if "is_active" in updates:
        user.is_active = updates["is_active"]


    db.commit()
    db.refresh(user)

    return {
        "message": "User updated successfully",
        "user_id": str(user.id),
        "email": user.email,
        "full_name": user.full_name,
        "phone": user.phone,
    }

@auth_router.delete("/delete/{user_id}")
def delete_user(
    _user: user_dependency,
    db: db_dependency,
    user_id: Annotated[UUID, Path(..., description="The UUID of the user to delete")],
) -> dict[str, str]:
    role = _user.get("role")
    if role != "PLATFORM_ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions for deletion",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = (
        db.query(models.Users)
        .filter(
            models.Users.id == user_id,
            models.Users.deleted_at.is_(None),
        )
        .first()
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    user.deleted_at = datetime.now(timezone.utc)
    db.commit()

    return {
        "message": "User deleted successfully",
        "user_id": str(user.id),
        "email": user.email,
    }