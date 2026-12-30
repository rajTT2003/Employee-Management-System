from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional
from src.models.payroll.Payslips import Payslips

@dataclass(frozen=True)
class PayslipsCreateDTO:
    payroll_run_id: int
    employee_id: int
    currency_code: str = 'JMD'

@dataclass(frozen=True)
class PayslipsUpdateDTO:
    payslip_id: int
    payroll_run_id: int
    employee_id: int
    currency_code: str
    gross_pay: Decimal
    total_deductions: Decimal
    net_pay: Decimal
    taxable_income: Decimal
    status: str
    calculated_at: Optional[datetime]

@dataclass(frozen=True)
class PayslipsResponseDTO:
    payslip_id: int
    payroll_run_id: int
    employee_id: int
    currency_code: str
    gross_pay: Decimal
    total_deductions: Decimal
    net_pay: Decimal
    taxable_income: Decimal
    status: str
    calculated_at: Optional[datetime]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_payslips(cls, payslip: Payslips) -> 'PayslipsResponseDTO':
        if payslip.payslip_id is None:
            raise ValueError('Cannot create a response DTO without a payslip ID')
        return cls(payslip.payslip_id, payslip.payroll_run_id, payslip.employee_id, payslip.currency_code, payslip.gross_pay, payslip.total_deductions, payslip.net_pay, payslip.taxable_income, payslip.status, payslip.calculated_at, payslip.created_at, payslip.updated_at)
