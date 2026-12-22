import pytest
from pydantic import ValidationError

from backend.app.schemas.user import UserCreate, UserResponse


def test_valid_user_registration():
    user = UserCreate(
        email="jasmine@example.com",
        full_name="Jasmine Joseph",
        password="QueryWise123!"
    )

    assert user.email == "jasmine@example.com"
    assert user.full_name == "Jasmine Joseph"
    assert user.password.get_secret_value() == "QueryWise123!"


def test_invalid_email_is_rejected():
    with pytest.raises(ValidationError):
        UserCreate(
            email="invalid-email",
            full_name="Jasmine Joseph",
            password="QueryWise123!"
        )


def test_short_password_is_rejected():
    with pytest.raises(ValidationError):
        UserCreate(
            email="jasmine@example.com",
            full_name="Jasmine Joseph",
            password="123"
        )


def test_short_full_name_is_rejected():
    with pytest.raises(ValidationError):
        UserCreate(
            email="jasmine@example.com",
            full_name="J",
            password="QueryWise123!"
        )


def test_user_response_does_not_expose_password():
    response = UserResponse(
        id=1,
        email="jasmine@example.com",
        full_name="Jasmine Joseph",
        is_active=True,
        created_at="2026-12-22T10:00:00Z"
    )

    response_data = response.model_dump()

    assert "password" not in response_data
    assert "password_hash" not in response_data