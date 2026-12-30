from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class PayslipStatutoryDeductions:
    payslip_id: int
    component_id: int
    description: str
    amount_deducted: Decimal
    statutory_deduction_id: Optional[int] = None
    taxable_basis: Decimal = Decimal('0')
    rate_applied: Decimal = Decimal('0')
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
