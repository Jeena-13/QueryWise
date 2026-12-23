from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from sqlalchemy.orm import Session

from backend.app.core.security import decode_access_token
from backend.app.db.dependencies import get_db
from backend.app.models.user import User


# Extract the bearer token from incoming requests
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:
    """
    Identify the authenticated user using their JWT token.
    """

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        # Decode and verify the JWT
        payload = decode_access_token(token)

        # Extract the user's ID
        user_id = int(payload["sub"])

    except (InvalidTokenError, KeyError, TypeError, ValueError):
        raise credentials_exception

    # Find the user in PostgreSQL
    user = db.get(User, user_id)

    # Reject missing or inactive accounts
    if user is None or not user.is_active:
        raise credentials_exception

    return user