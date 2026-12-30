from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class Payslips:
    payroll_run_id: int
    employee_id: int
    payslip_id: Optional[int] = None
    calculated_at: Optional[datetime] = None
    currency_code: str = 'JMD'
    gross_pay: Decimal = Decimal('0')
    total_deductions: Decimal = Decimal('0')
    net_pay: Decimal = Decimal('0')
    taxable_income: Decimal = Decimal('0')
    status: str = 'DRAFT'
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
