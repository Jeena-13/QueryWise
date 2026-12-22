from uuid import uuid4

import pytest

from backend.app.core.security import verify_password
from backend.app.db.session import SessionLocal
from backend.app.schemas.user import UserCreate
from backend.app.services.user_service import (
    register_user,
    EmailAlreadyRegisteredError,
)

def test_register_user_stores_hashed_password():
    db = SessionLocal()

    password = "QueryWiseTest123!"
    email = f"{uuid4().hex}@example.com"
    try:
        user_data = UserCreate(
            email=email,
            full_name="QueryWise Test User",
            password=password
        )

        user = register_user(db, user_data)

        assert user.id is not None
        assert user.email == email

        # Original password must not be stored
        assert user.password_hash != password

        # Stored hash must verify against the original password
        assert verify_password(password, user.password_hash)

        # Verify the database record
        user_id = user.id
        db.expire_all()

        stored_user = db.get(type(user), user_id)

        assert stored_user is not None
        assert stored_user.email == email

    finally:
        db.rollback()
        db.close()

def test_duplicate_email_is_rejected():
    db = SessionLocal()
    email = f"{uuid4().hex}@example.com"
    user_data = UserCreate(
        email=email,
        full_name="QueryWise Test User",
        password="QueryWiseTest123!"
    )

    try:
        # Register the first user
        register_user(db, user_data)

        # Attempt to register again with the same email
        with pytest.raises(EmailAlreadyRegisteredError):
            register_user(db, user_data)

    finally:
        db.rollback()
        db.close()