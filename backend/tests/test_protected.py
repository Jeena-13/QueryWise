from datetime import timedelta
from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import delete, update

from backend.app.main import app
from backend.app.core.security import create_access_token
from backend.app.db.session import SessionLocal
from backend.app.models import User


client = TestClient(app)


def cleanup_test_user(email: str):
    """Remove a temporary test account from PostgreSQL."""

    db = SessionLocal()

    try:
        db.execute(
            delete(User).where(User.email == email)
        )
        db.commit()
    finally:
        db.close()


def create_test_user():
    """Register a temporary user through the API."""

    email = f"{uuid4().hex}@example.com"

    response = client.post(
        "/auth/register",
        json={
            "email": email,
            "full_name": "Protected Endpoint Test",
            "password": "QueryWiseTest123!"
        }
    )

    assert response.status_code == 201

    return email, response.json()


def test_profile_requires_authentication():
    response = client.get("/auth/me")

    assert response.status_code == 401


def test_profile_returns_authenticated_user():
    email, user_data = create_test_user()

    try:
        token = create_access_token(
            user_id=user_data["id"]
        )

        response = client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200

        data = response.json()

        assert data["id"] == user_data["id"]
        assert data["email"] == email
        assert data["full_name"] == "Protected Endpoint Test"

        assert "password" not in data
        assert "password_hash" not in data

    finally:
        cleanup_test_user(email)


def test_profile_rejects_invalid_token():
    response = client.get(
        "/auth/me",
        headers={"Authorization": "Bearer invalid-token"}
    )

    assert response.status_code == 401


def test_profile_rejects_expired_token():
    email, user_data = create_test_user()

    try:
        token = create_access_token(
            user_id=user_data["id"],
            expires_delta=timedelta(seconds=-1)
        )

        response = client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 401

    finally:
        cleanup_test_user(email)


def test_inactive_user_cannot_access_profile():
    email, user_data = create_test_user()

    try:
        db = SessionLocal()

        try:
            db.execute(
                update(User)
                .where(User.id == user_data["id"])
                .values(is_active=False)
            )
            db.commit()
        finally:
            db.close()

        token = create_access_token(
            user_id=user_data["id"]
        )

        response = client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 401

    finally:
        cleanup_test_user(email)