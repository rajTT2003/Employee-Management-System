from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.security.UserRoles import UserRoles

@dataclass(frozen=True)
class UserRolesCreateDTO:
    user_id: int
    role_id: int

@dataclass(frozen=True)
class UserRolesUpdateDTO:
    user_role_id: int
    user_id: int
    role_id: int

@dataclass(frozen=True)
class UserRolesResponseDTO:
    user_role_id: int
    user_id: int
    role_id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_user_roles(cls, user_role: UserRoles) -> 'UserRolesResponseDTO':
        if user_role.user_role_id is None:
            raise ValueError('Cannot create a response DTO without a user role ID')
        return cls(user_role.user_role_id, user_role.user_id, user_role.role_id, user_role.created_at, user_role.updated_at)
