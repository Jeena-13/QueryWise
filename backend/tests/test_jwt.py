from datetime import timedelta

import pytest
from jwt.exceptions import InvalidTokenError

from backend.app.core.security import (
    create_access_token,
    decode_access_token,
)


def test_create_and_decode_access_token():
    token = create_access_token(user_id=12)

    payload = decode_access_token(token)

    assert payload["sub"] == "12"
    assert "iat" in payload
    assert "exp" in payload


def test_expired_token_is_rejected():
    token = create_access_token(
        user_id=12,
        expires_delta=timedelta(seconds=-1)
    )

    with pytest.raises(InvalidTokenError):
        decode_access_token(token)


def test_tampered_token_is_rejected():
    token = create_access_token(user_id=12)

    # Modify the signature portion of the token
    parts = token.split(".")
    parts[2] = (
        ("A" if parts[2][0] != "A" else "B")
        + parts[2][1:]
    )
    tampered_token = ".".join(parts)

    with pytest.raises(InvalidTokenError):
        decode_access_token(tampered_token)


def test_invalid_token_is_rejected():
    with pytest.raises(InvalidTokenError):
        decode_access_token("this-is-not-a-valid-jwt")