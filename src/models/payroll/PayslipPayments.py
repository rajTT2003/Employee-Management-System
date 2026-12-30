from dataclasses import dataclass
from decimal import Decimal
from datetime import date, datetime
from typing import Optional


@dataclass
class PayslipPayments:
    payslip_id: int
    amount: Decimal
    payment_method: str
    payment_date: date
    payment_id: Optional[int] = None
    payment_reference: Optional[str] = None
    status: str = 'PENDING'
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
