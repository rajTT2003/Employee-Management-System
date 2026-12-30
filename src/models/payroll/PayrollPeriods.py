from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class PayrollPeriods:
    company_id: int
    pay_frequency_id: int
    period_start: date
    period_end: date
    payment_date: date
    period_id: Optional[int] = None
    status: str = 'OPEN'
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
