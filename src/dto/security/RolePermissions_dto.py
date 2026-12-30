from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.security.RolePermissions import RolePermissions

@dataclass(frozen=True)
class RolePermissionsCreateDTO:
    role_id: int
    permission_id: int

@dataclass(frozen=True)
class RolePermissionsUpdateDTO:
    role_permission_id: int
    role_id: int
    permission_id: int

@dataclass(frozen=True)
class RolePermissionsResponseDTO:
    role_permission_id: int
    role_id: int
    permission_id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_role_permissions(cls, role_permission: RolePermissions) -> 'RolePermissionsResponseDTO':
        if role_permission.role_permission_id is None:
            raise ValueError('Cannot create a response DTO without a role permission ID')
        return cls(role_permission.role_permission_id, role_permission.role_id, role_permission.permission_id, role_permission.created_at, role_permission.updated_at)
