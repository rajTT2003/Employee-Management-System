from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.security.Users import Users

@dataclass(frozen=True)
class UsersCreateDTO:
    email: str
    password_hash: str

@dataclass(frozen=True)
class UsersUpdateDTO:
    user_id: int
    email: str
    is_active: bool

@dataclass(frozen=True)
class UsersResponseDTO:
    user_id: int
    email: str
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_users(cls, user: Users) -> 'UsersResponseDTO':
        if user.user_id is None:
            raise ValueError('Cannot create a response DTO without a user ID')
        return cls(user.user_id, user.email, user.is_active, user.created_at, user.updated_at)
