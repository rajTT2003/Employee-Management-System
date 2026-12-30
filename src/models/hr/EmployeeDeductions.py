from dataclasses import dataclass
from decimal import Decimal
from datetime import date, datetime
from typing import Optional


@dataclass
class EmployeeDeductions:
    employee_id: int
    deduction_type_id: int
    amount_or_rate: Decimal
    frequency: str
    start_date: date
    employee_deduction_id: Optional[int] = None
    end_date: Optional[date] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
