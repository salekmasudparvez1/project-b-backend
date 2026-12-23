from datetime import datetime
from typing import Annotated, ClassVar
from uuid import UUID

from fastapi import Form
from pydantic import ( BaseModel,Field, ConfigDict, TypeAdapter, ValidationError , field_validator ,EmailStr)
import re
from enum import Enum


class GlobalRoleEnum(str, Enum):
    PLATFORM_ADMIN = "PLATFORM_ADMIN"
    USER = "USER"

class UserCreateSchema(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    ALLOWED_COUNTRY_CODES: ClassVar[tuple[str, ...]] = (
        "+880",
        "+1",
        "+44",
    )

    full_name: str = Field(..., min_length=2, max_length=255)
    email: EmailStr = Field(..., max_length=255)
    username: str | None = Field(default=None, min_length=3, max_length=255)
    password: str = Field(..., min_length=8, max_length=72)
    phone: str | None = Field(default=None, max_length=20)

    global_role: GlobalRoleEnum = Field(
        default=GlobalRoleEnum.USER
    )

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: EmailStr) -> str:
        return str(value).lower()

    @field_validator("password")
    @classmethod
    def validate_password_strength(cls, value: str) -> str:

        if not re.search(r"[A-Z]", value):
            raise ValueError(
                "Password must contain at least one uppercase letter"
            )

        if not re.search(r"[a-z]", value):
            raise ValueError(
                "Password must contain at least one lowercase letter"
            )

        if not re.search(r"\d", value):
            raise ValueError(
                "Password must contain at least one digit"
            )

        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str | None) -> str | None:

        if value is None:
            return value

        cleaned = re.sub(r"[\s\-()]", "", value)

        if not cleaned.startswith(cls.ALLOWED_COUNTRY_CODES):
            raise ValueError(
                f"Phone must start with one of {cls.ALLOWED_COUNTRY_CODES}"
            )

        if not re.fullmatch(r"\+[1-9]\d{7,14}", cleaned):
            raise ValueError("Invalid phone number format")

        return cleaned

    @classmethod
    def as_form(
        cls,
        full_name: Annotated[str, Form()],
        email: Annotated[EmailStr, Form()],
        password: Annotated[str, Form()],
        phone: Annotated[str | None, Form()] = None,
        username: Annotated[str | None, Form()] = None,
        
       
    ) -> "UserCreateSchema":

        return cls(
            full_name=full_name,
            username=username,
            email=email,
            password=password,
            phone=phone,
            global_role=GlobalRoleEnum.USER,
        )
        
email_adapter = TypeAdapter(EmailStr)
class UserLoginSchema(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    username_email_identifier: str = Field(
        ...,
        min_length=3,
        max_length=255,
    )
    password: str = Field(
        ...,
        min_length=8,
        max_length=72,
    )

    @field_validator("username_email_identifier")
    @classmethod
    def validate_username_or_email(cls, value: str) -> str:

        if "@" in value:
            try:
                return str(email_adapter.validate_python(value)).lower()
            except ValidationError:
                raise ValueError("Please provide a valid email address")

        if not re.fullmatch(r"[a-zA-Z0-9_.-]+", value):
            raise ValueError("Invalid username format")

        return value

    
    @classmethod
    def as_form(
        cls,
        username_email_identifier: Annotated[str, Form(alias="Enter your email or username")] = "admin@admin.com",
        password: Annotated[str, Form(alias="Enter your password")] = "Demo@1234",
    ):
        return cls(
            username_email_identifier=username_email_identifier,
            password=password,
        )
class UserUpdateSchema(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )
    ALLOWED_COUNTRY_CODES: ClassVar[tuple[str, ...]] = (
        "+880",
        "+1",
        "+44",
    )

    full_name: str | None = Field(default=None, min_length=2, max_length=255)
    phone: str | None = Field(default=None, max_length=20)
    global_role: GlobalRoleEnum | None = Field(default=None)
    is_active: bool | None = Field(default=None)
    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str | None) -> str | None:
        if not value:
            return None

        # Remove any non-digit characters
        cleaned = re.sub(r"[^\d+]", "", value)
        print('---------->',cleaned)
        if not cleaned.startswith(cls.ALLOWED_COUNTRY_CODES):
            raise ValueError(
                f"Phone must start with one of {cls.ALLOWED_COUNTRY_CODES}"
            )

        if not re.fullmatch(r"\+[1-9]\d{7,14}", cleaned):
            raise ValueError("Invalid phone number format")

        return cleaned
    @field_validator("global_role")
    @classmethod
    def validate_global_role(cls, value: GlobalRoleEnum | None) -> GlobalRoleEnum | None:
        if not value:
            return None

        return value

   

class UserProfileUpdateSchema(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )
    ALLOWED_COUNTRY_CODES: ClassVar[tuple[str, ...]] = (
        "+880",
        "+1",
        "+44",
    )
    
    full_name: str | None = Field(default=None, min_length=2, max_length=255)
    phone: str | None = Field(default=None, max_length=20)
    
    
    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str | None) -> str | None:
        if not value:
            return None

        # Remove any non-digit characters
        cleaned = re.sub(r"[^\d+]", "", value)
        print('---------->',cleaned)
        if not cleaned.startswith(cls.ALLOWED_COUNTRY_CODES):
            raise ValueError(
                f"Phone must start with one of {cls.ALLOWED_COUNTRY_CODES}"
            )

        if not re.fullmatch(r"\+[1-9]\d{7,14}", cleaned):
            raise ValueError("Invalid phone number format")

        return cleaned
 

   


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
class UserSessionCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    user_id: UUID
    ip_address: str | None
    user_agent: str | None
    expires_at: datetime
    is_revoked: bool
    created_at: datetime
    refresh_token_hash: str