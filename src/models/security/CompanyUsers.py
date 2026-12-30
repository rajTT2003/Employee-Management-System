from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class CompanyUsers:
    company_id: int
    user_id: int
    company_user_id: Optional[int] = None
    employee_id: Optional[int] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
