from backend.app.api.dependencies import get_current_user
from backend.app.models.user import User
from fastapi.security import OAuth2PasswordRequestForm

from backend.app.schemas.token import Token
from backend.app.services.auth_service import (
    authenticate_user,
    login_user,
)
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.db.dependencies import get_db
from backend.app.schemas.user import UserCreate, UserResponse
from backend.app.services.user_service import (
    register_user,
    EmailAlreadyRegisteredError,
)


# Create an authentication router
router = APIRouter()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Register a new QueryWise user.
    """

    try:
        # Create the user using our registration service
        user = register_user(db, user_data)

        # Save the transaction in PostgreSQL
        db.commit()

        # Refresh the user to retrieve database-generated values
        db.refresh(user)

        return user

    except EmailAlreadyRegisteredError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists."
        )

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This registration conflicts with an existing record."
        )
@router.post(
    "/login",
    response_model=Token
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Authenticate a user and return a JWT access token.
    """

    user = authenticate_user(
        db,
        form_data.username,
        form_data.password
    )

    # Reject invalid credentials
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # Generate an access token
    return login_user(user)

@router.get(
    "/me",
    response_model=UserResponse
)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    """
    Return the profile of the currently authenticated user.
    """

    return current_user