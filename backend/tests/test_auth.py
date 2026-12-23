from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import delete, select

from backend.app.main import app
from backend.app.db.session import SessionLocal
from backend.app.models import User
from backend.app.core.security import verify_password


client = TestClient(app)


def cleanup_test_user(email: str):
    db = SessionLocal()
    try:
        db.execute(
            delete(User).where(User.email == email)
        )
        db.commit()
    finally:
        db.close()


def test_register_endpoint_creates_user():
    email = f"{uuid4().hex}@example.com"
    password = "QueryWiseTest123!"

    try:
        response = client.post(
            "/auth/register",
            json={
                "email": email,
                "full_name": "Test User",
                "password": password
            }
        )

        assert response.status_code == 201

        data = response.json()

        assert data["email"] == email
        assert data["full_name"] == "Test User"
        assert "password" not in data
        assert "password_hash" not in data

        db = SessionLocal()
        try:
            user = db.scalar(
                select(User).where(User.email == email)
            )

            assert user is not None
            assert user.password_hash != password
            assert verify_password(password, user.password_hash)
        finally:
            db.close()

    finally:
        cleanup_test_user(email)


def test_register_endpoint_rejects_duplicate_email():
    email = f"{uuid4().hex}@example.com"

    try:
        payload = {
            "email": email,
            "full_name": "Test User",
            "password": "QueryWiseTest123!"
        }

        first_response = client.post(
            "/auth/register",
            json=payload
        )

        assert first_response.status_code == 201

        second_response = client.post(
            "/auth/register",
            json=payload
        )

        assert second_response.status_code == 409

    finally:
        cleanup_test_user(email)
def test_login_endpoint_returns_access_token():
    email = f"{uuid4().hex}@example.com"
    password = "QueryWiseTest123!"

    try:
        registration = client.post(
            "/auth/register",
            json={
                "email": email,
                "full_name": "Login Test User",
                "password": password
            }
        )

        assert registration.status_code == 201

        response = client.post(
            "/auth/login",
            data={
                "username": email,
                "password": password
            }
        )

        assert response.status_code == 200
        assert response.json()["access_token"]
        assert response.json()["token_type"] == "bearer"

    finally:
        cleanup_test_user(email)


def test_login_endpoint_rejects_wrong_password():
    email = f"{uuid4().hex}@example.com"

    try:
        registration = client.post(
            "/auth/register",
            json={
                "email": email,
                "full_name": "Login Test User",
                "password": "QueryWiseTest123!"
            }
        )

        assert registration.status_code == 201

        response = client.post(
            "/auth/login",
            data={
                "username": email,
                "password": "WrongPassword123!"
            }
        )

        assert response.status_code == 401

    finally:
        cleanup_test_user(email)