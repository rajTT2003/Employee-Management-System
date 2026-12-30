from dataclasses import dataclass
from decimal import Decimal
from datetime import date, datetime
from typing import Optional


@dataclass
class EmployeeAllowances:
    employee_id: int
    earning_type_id: int
    amount: Decimal
    frequency: str
    start_date: date
    employee_allowance_id: Optional[int] = None
    end_date: Optional[date] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
