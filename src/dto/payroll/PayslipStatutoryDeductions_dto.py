from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional
from src.models.payroll.PayslipStatutoryDeductions import PayslipStatutoryDeductions

@dataclass(frozen=True)
class PayslipStatutoryDeductionsCreateDTO:
    payslip_id: int
    component_id: int
    description: str
    amount_deducted: Decimal
    taxable_basis: Decimal = Decimal('0')
    rate_applied: Decimal = Decimal('0')

@dataclass(frozen=True)
class PayslipStatutoryDeductionsUpdateDTO:
    statutory_deduction_id: int
    payslip_id: int
    component_id: int
    description: str
    taxable_basis: Decimal
    rate_applied: Decimal
    amount_deducted: Decimal

@dataclass(frozen=True)
class PayslipStatutoryDeductionsResponseDTO:
    statutory_deduction_id: int
    payslip_id: int
    component_id: int
    description: str
    taxable_basis: Decimal
    rate_applied: Decimal
    amount_deducted: Decimal
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_payslip_statutory_deductions(cls, deduction: PayslipStatutoryDeductions) -> 'PayslipStatutoryDeductionsResponseDTO':
        if deduction.statutory_deduction_id is None:
            raise ValueError('Cannot create a response DTO without a statutory deduction ID')
        return cls(deduction.statutory_deduction_id, deduction.payslip_id, deduction.component_id, deduction.description, deduction.taxable_basis, deduction.rate_applied, deduction.amount_deducted, deduction.created_at, deduction.updated_at)
