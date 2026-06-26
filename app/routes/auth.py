from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.user_model import User

from app.schemas.auth_schema import (
    UserSignup,
    UserLogin,
    UserProfileResponse,
    UpdateProfileRequest,
    ThemeRequest,
    LanguageRequest,
    AIStyleRequest,
    NotificationRequest,
)

from app.services.auth_service import (
    create_user,
    authenticate_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


# =====================================
# SIGNUP
# =====================================

@router.post("/signup")
def signup(
    user: UserSignup,
    db: Session = Depends(get_db)
):
    result = create_user(
        db,
        user
    )

    if not result:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    return {
        "message":
        "✅ User created successfully"
    }


# =====================================
# LOGIN
# =====================================

@router.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    token = authenticate_user(
        db,
        user.email,
        user.password
    )

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# =====================================
# GET PROFILE
# =====================================

@router.get(
    "/profile",
    response_model=UserProfileResponse
)
def get_profile(
    db: Session = Depends(get_db)
):
    user = db.query(User).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# =====================================
# UPDATE PROFILE
# =====================================

@router.put(
    "/profile",
    response_model=UserProfileResponse
)
def update_profile(
    payload: UpdateProfileRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.first_name = payload.first_name
    user.last_name = payload.last_name
    user.phone_number = payload.phone_number

    db.commit()
    db.refresh(user)

    return user


# =====================================
# UPDATE THEME
# =====================================

@router.put("/theme")
def update_theme(
    payload: ThemeRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.theme = payload.theme

    db.commit()

    return {
        "message":
        "Theme updated successfully"
    }


# =====================================
# UPDATE LANGUAGE
# =====================================

@router.put("/language")
def update_language(
    payload: LanguageRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.language = payload.language

    db.commit()

    return {
        "message":
        "Language updated successfully"
    }


# =====================================
# UPDATE AI STYLE
# =====================================

@router.put("/ai-style")
def update_ai_style(
    payload: AIStyleRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.ai_style = payload.ai_style

    db.commit()

    return {
        "message":
        "AI Style updated successfully"
    }


# =====================================
# UPDATE NOTIFICATIONS
# =====================================

@router.put("/notifications")
def update_notifications(
    payload: NotificationRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.email_notifications = (
        payload.email_notifications
    )

    db.commit()

    return {
        "message":
        "Notification settings updated"
    }


# =====================================
# CURRENT USER
# =====================================

@router.get("/me")
def current_user(
    db: Session = Depends(get_db)
):
    user = db.query(User).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "theme": user.theme,
        "language": user.language,
        "role": user.role
    }