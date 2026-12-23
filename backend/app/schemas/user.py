from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    SecretStr,
)


# Data accepted when a new user registers
class UserCreate(BaseModel):

    email: EmailStr

    full_name: str = Field(
        min_length=2,
        max_length=150
    )

    password: SecretStr = Field(
        min_length=8
    )


# Data returned to the client
class UserResponse(BaseModel):

    id: int
    email: EmailStr
    full_name: str
    is_active: bool
    created_at: datetime

    # Allow conversion from SQLAlchemy model objects
    model_config = ConfigDict(from_attributes=True)