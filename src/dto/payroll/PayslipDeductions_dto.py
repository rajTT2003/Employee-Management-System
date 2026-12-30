from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional
from src.models.payroll.PayslipDeductions import PayslipDeductions

@dataclass(frozen=True)
class PayslipDeductionsCreateDTO:
    payslip_id: int
    deduction_type_id: int
    description: str
    amount_deducted: Decimal
    employee_deduction_id: Optional[int] = None

@dataclass(frozen=True)
class PayslipDeductionsUpdateDTO:
    slip_deduction_id: int
    payslip_id: int
    employee_deduction_id: Optional[int]
    deduction_type_id: int
    description: str
    amount_deducted: Decimal

@dataclass(frozen=True)
class PayslipDeductionsResponseDTO:
    slip_deduction_id: int
    payslip_id: int
    employee_deduction_id: Optional[int]
    deduction_type_id: int
    description: str
    amount_deducted: Decimal
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_payslip_deductions(cls, deduction: PayslipDeductions) -> 'PayslipDeductionsResponseDTO':
        if deduction.slip_deduction_id is None:
            raise ValueError('Cannot create a response DTO without a payslip deduction ID')
        return cls(deduction.slip_deduction_id, deduction.payslip_id, deduction.employee_deduction_id, deduction.deduction_type_id, deduction.description, deduction.amount_deducted, deduction.created_at, deduction.updated_at)
