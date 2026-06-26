from typing import Optional

from pydantic import BaseModel, EmailStr, Field


# ==========================================
# COMMON BASE
# ==========================================

class UserBase(BaseModel):
    email: EmailStr = Field(
        ...,
        example="user@gmail.com"
    )


# ==========================================
# SIGNUP REQUEST
# ==========================================

class UserSignup(BaseModel):
    first_name: str = Field(
        ...,
        example="Sanjeevi"
    )

    last_name: str = Field(
        ...,
        example="Ponnusamy"
    )

    email: EmailStr = Field(
        ...,
        example="user@gmail.com"
    )

    country_code: str = Field(
        ...,
        example="+91"
    )

    phone_number: str = Field(
        ...,
        example="9876543210"
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=50,
        example="Password123"
    )


# ==========================================
# LOGIN REQUEST
# ==========================================

class UserLogin(UserBase):
    password: str = Field(
        ...,
        min_length=8,
        max_length=50,
        example="Password123"
    )


# ==========================================
# SIGNUP RESPONSE
# ==========================================

class SignupResponse(BaseModel):
    message: str


# ==========================================
# LOGIN RESPONSE
# ==========================================

class LoginResponse(BaseModel):
    message: str
    access_token: Optional[str] = None
    token_type: Optional[str] = "bearer"


# ==========================================
# USER PROFILE RESPONSE
# ==========================================

class UserProfileResponse(BaseModel):
    id: int

    first_name: str
    last_name: str

    email: str

    country_code: str
    phone_number: str

    profile_image: Optional[str] = None

    theme: str

    language: str

    ai_style: str

    email_notifications: str

    role: str

    class Config:
        from_attributes = True


# ==========================================
# UPDATE PROFILE REQUEST
# ==========================================

class UpdateProfileRequest(BaseModel):
    first_name: str = Field(
        ...,
        example="Sanjeevi"
    )

    last_name: str = Field(
        ...,
        example="Ponnusamy"
    )

    phone_number: str = Field(
        ...,
        example="9876543210"
    )


# ==========================================
# UPDATE THEME REQUEST
# ==========================================

class ThemeRequest(BaseModel):
    theme: str = Field(
        ...,
        example="dark"
    )


# ==========================================
# UPDATE LANGUAGE REQUEST
# ==========================================

class LanguageRequest(BaseModel):
    language: str = Field(
        ...,
        example="en"
    )


# ==========================================
# UPDATE AI STYLE REQUEST
# ==========================================

class AIStyleRequest(BaseModel):
    ai_style: str = Field(
        ...,
        example="professional"
    )


# ==========================================
# UPDATE NOTIFICATION REQUEST
# ==========================================

class NotificationRequest(BaseModel):
    email_notifications: str = Field(
        ...,
        example="enabled"
    )


# ==========================================
# GENERIC RESPONSE
# ==========================================

class MessageResponse(BaseModel):
    message: str