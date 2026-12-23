from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.core.security import (
    verify_password,
    create_access_token,
)
from backend.app.models.user import User


def authenticate_user(
    db: Session,
    email: str,
    password: str
) -> User | None:
    """
    Authenticate a user using email and password.
    """

    # Find the user by email
    user = db.scalar(
        select(User).where(User.email == email)
    )

    # Reject unknown users
    if user is None:
        return None

    # Verify the submitted password
    if not verify_password(password, user.password_hash):
        return None

    # Reject inactive accounts
    if not user.is_active:
        return None

    return user


def login_user(user: User) -> dict:
    """
    Generate an access token for an authenticated user.
    """

    access_token = create_access_token(
        user_id=user.id
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }