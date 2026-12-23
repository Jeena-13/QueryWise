from uuid import uuid4

from sqlalchemy.orm import Session

from backend.app.core.security import decode_access_token
from backend.app.db.session import SessionLocal
from backend.app.schemas.user import UserCreate
from backend.app.services.user_service import register_user
from backend.app.services.auth_service import (
    authenticate_user,
    login_user,
)


def create_test_user(db: Session, is_active: bool = True):
    """Create a temporary user for authentication tests."""

    user_data = UserCreate(
        email=f"{uuid4().hex}@example.com",
        full_name="Authentication Test User",
        password="QueryWiseTest123!",
    )

    user = register_user(db, user_data)
    user.is_active = is_active
    db.flush()

    return user


def test_successful_user_authentication():
    db = SessionLocal()

    try:
        user = create_test_user(db)

        authenticated_user = authenticate_user(
            db,
            user.email,
            "QueryWiseTest123!",
        )

        assert authenticated_user is not None
        assert authenticated_user.id == user.id

    finally:
        db.rollback()
        db.close()


def test_login_rejects_incorrect_password():
    db = SessionLocal()

    try:
        user = create_test_user(db)

        authenticated_user = authenticate_user(
            db,
            user.email,
            "WrongPassword123!",
        )

        assert authenticated_user is None

    finally:
        db.rollback()
        db.close()


def test_login_rejects_unknown_email():
    db = SessionLocal()

    try:
        authenticated_user = authenticate_user(
            db,
            f"{uuid4().hex}@example.com",
            "QueryWiseTest123!",
        )

        assert authenticated_user is None

    finally:
        db.rollback()
        db.close()


def test_login_rejects_inactive_user():
    db = SessionLocal()

    try:
        user = create_test_user(db, is_active=False)

        authenticated_user = authenticate_user(
            db,
            user.email,
            "QueryWiseTest123!",
        )

        assert authenticated_user is None

    finally:
        db.rollback()
        db.close()


def test_login_generates_access_token():
    db = SessionLocal()

    try:
        user = create_test_user(db)

        token_data = login_user(user)

        assert token_data["token_type"] == "bearer"
        assert token_data["access_token"]

        payload = decode_access_token(
            token_data["access_token"]
        )

        assert payload["sub"] == str(user.id)

    finally:
        db.rollback()
        db.close()