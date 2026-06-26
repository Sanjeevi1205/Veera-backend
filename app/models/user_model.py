from sqlalchemy import Column, Integer, String
from app.db.database import Base


class User(Base):
    __tablename__ = "users"

    # ------------------------
    # Primary Information
    # ------------------------

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    first_name = Column(
        String,
        nullable=False
    )

    last_name = Column(
        String,
        nullable=False
    )

    email = Column(
        String,
        unique=True,
        index=True,
        nullable=False
    )

    country_code = Column(
        String,
        nullable=False
    )

    phone_number = Column(
        String,
        nullable=False
    )

    password_hash = Column(
        String,
        nullable=False
    )

    # ------------------------
    # Profile Information
    # ------------------------

    profile_image = Column(
        String,
        nullable=True,
        default=None
    )

    # ------------------------
    # Personalization
    # ------------------------

    theme = Column(
        String,
        nullable=False,
        default="light"
    )

    language = Column(
        String,
        nullable=False,
        default="en"
    )

    ai_style = Column(
        String,
        nullable=False,
        default="professional"
    )

    # ------------------------
    # Notifications
    # ------------------------

    email_notifications = Column(
        String,
        nullable=False,
        default="enabled"
    )

    # ------------------------
    # User Role
    # ------------------------

    role = Column(
        String,
        nullable=False,
        default="user"
    )