from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class PayslipDeductions:
    payslip_id: int
    deduction_type_id: int
    description: str
    amount_deducted: Decimal
    slip_deduction_id: Optional[int] = None
    employee_deduction_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
