from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.security.Roles import Roles

@dataclass(frozen=True)
class RolesCreateDTO:
    role_name: str
    description: Optional[str] = None

@dataclass(frozen=True)
class RolesUpdateDTO:
    role_id: int
    role_name: str
    description: Optional[str]

@dataclass(frozen=True)
class RolesResponseDTO:
    role_id: int
    role_name: str
    description: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_roles(cls, role: Roles) -> 'RolesResponseDTO':
        if role.role_id is None:
            raise ValueError('Cannot create a response DTO without a role ID')
        return cls(role.role_id, role.role_name, role.description, role.created_at, role.updated_at)
