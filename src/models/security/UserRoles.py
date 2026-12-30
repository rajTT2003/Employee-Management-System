from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class UserRoles:
    user_id: int
    role_id: int
    user_role_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
