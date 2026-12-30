from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class PayslipAdjustments:
    payslip_id: int
    adjustment_type: str
    amount: Decimal
    reason: str
    created_by: int
    adjustment_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
