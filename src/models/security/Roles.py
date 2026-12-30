from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Roles:
    role_name: str
    role_id: Optional[int] = None
    description: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
