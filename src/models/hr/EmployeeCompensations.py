from dataclasses import dataclass
from decimal import Decimal
from datetime import date, datetime
from typing import Optional


@dataclass
class EmployeeCompensations:
    employee_id: int
    pay_type: str
    base_rate: Decimal
    pay_frequency_id: int
    effective_from: date
    compensation_id: Optional[int] = None
    currency_code: str = 'JMD'
    effective_to: Optional[date] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
