from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.security.Permissions import Permissions

@dataclass(frozen=True)
class PermissionsCreateDTO:
    permission_name: str
    description: Optional[str] = None

@dataclass(frozen=True)
class PermissionsUpdateDTO:
    permission_id: int
    permission_name: str
    description: Optional[str]

@dataclass(frozen=True)
class PermissionsResponseDTO:
    permission_id: int
    permission_name: str
    description: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_permissions(cls, permission: Permissions) -> 'PermissionsResponseDTO':
        if permission.permission_id is None:
            raise ValueError('Cannot create a response DTO without a permission ID')
        return cls(permission.permission_id, permission.permission_name, permission.description, permission.created_at, permission.updated_at)
