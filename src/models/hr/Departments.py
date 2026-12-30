from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Departments:
    company_id: int
    department_name: str
    department_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
