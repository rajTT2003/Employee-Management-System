from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class PayslipEarnings:
    payslip_id: int
    earning_type_id: int
    description: str
    amount_earned: Decimal
    slip_earning_id: Optional[int] = None
    quantity: Decimal = Decimal('1')
    rate_applied: Decimal = Decimal('0')
    is_taxable: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
