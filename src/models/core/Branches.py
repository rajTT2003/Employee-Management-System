from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Branches:
    company_id: int
    branch_name: str
    branch_id: Optional[int] = None
    address_id: Optional[int] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
