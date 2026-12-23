from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.core.security import hash_password
from backend.app.models.user import User
from backend.app.schemas.user import UserCreate


class EmailAlreadyRegisteredError(Exception):
    """Raised when a user tries to register with an existing email."""


def register_user(db: Session, user_data: UserCreate) -> User:
    """
    Create a new user after validating the email and hashing the password.
    """

    # Check whether the email is already registered
    existing_user = db.scalar(
        select(User).where(User.email == user_data.email)
    )

    if existing_user:
        raise EmailAlreadyRegisteredError(
            "This email is already registered."
        )

    # Create a user with a hashed password
    new_user = User(
        email=str(user_data.email),
        full_name=user_data.full_name.strip(),
        password_hash=hash_password(
            user_data.password.get_secret_value()
        )
    )

    # Add the user to the database session
    db.add(new_user)

    # Send the SQL INSERT to PostgreSQL
    # The caller will decide when to commit the transaction.
    db.flush()

    return new_user