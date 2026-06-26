from sqlalchemy.orm import Session

from app.models.user_model import User
from app.schemas.auth_schema import UserSignup

from app.utils.security import (
    hash_password,
    verify_password,
    create_access_token,
)


def create_user(
    db: Session,
    user_data: UserSignup
):
    existing_user = (
        db.query(User)
        .filter(User.email == user_data.email)
        .first()
    )

    if existing_user:
        return None

    new_user = User(
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        email=user_data.email,
        country_code=user_data.country_code,
        phone_number=user_data.phone_number,
        password_hash=hash_password(
            user_data.password
        ),
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def authenticate_user(
    db: Session,
    email: str,
    password: str
):
    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if not user:
        return None

    if not verify_password(
        password,
        user.password_hash
    ):
        return None

    token = create_access_token(
        {"sub": user.email}
    )

    return token