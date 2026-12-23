from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash
from jwt import InvalidTokenError

from backend.app.core.config import (
    JWT_SECRET_KEY,
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES,
)


# Password hashing utility using Argon2
password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """Convert a plain-text password into a secure hash."""
    return password_hash.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    """Verify a password against its stored hash."""
    return password_hash.verify(
        plain_password,
        hashed_password
    )


# JWT signing algorithm
ALGORITHM = "HS256"


def create_access_token(
    user_id: int,
    expires_delta: timedelta | None = None
) -> str:
    """
    Create a signed JWT access token for an authenticated user.
    """

    now = datetime.now(timezone.utc)

    if expires_delta is None:
        expires_delta = timedelta(
            minutes=JWT_ACCESS_TOKEN_EXPIRE_MINUTES
        )

    expire = now + expires_delta

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": expire,
    }

    token = jwt.encode(
        payload,
        JWT_SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


def decode_access_token(token: str) -> dict:
    """
    Verify a JWT and return its payload.
    Raises InvalidTokenError for invalid or expired tokens.
    """

    payload = jwt.decode(
        token,
        JWT_SECRET_KEY,
        algorithms=[ALGORITHM],
        options={
            "require": ["sub", "iat", "exp"]
        }
    )

    if not isinstance(payload.get("sub"), str):
        raise InvalidTokenError("Invalid token subject.")

    return payload