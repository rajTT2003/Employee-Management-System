from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class RolePermissions:
    role_id: int
    permission_id: int
    role_permission_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
