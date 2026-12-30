from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional
from src.models.payroll.PayslipAdjustments import PayslipAdjustments

@dataclass(frozen=True)
class PayslipAdjustmentsCreateDTO:
    payslip_id: int
    adjustment_type: str
    amount: Decimal
    reason: str
    created_by: int

@dataclass(frozen=True)
class PayslipAdjustmentsUpdateDTO:
    adjustment_id: int
    payslip_id: int
    adjustment_type: str
    amount: Decimal
    reason: str
    created_by: int

@dataclass(frozen=True)
class PayslipAdjustmentsResponseDTO:
    adjustment_id: int
    payslip_id: int
    adjustment_type: str
    amount: Decimal
    reason: str
    created_by: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_payslip_adjustments(cls, adjustment: PayslipAdjustments) -> 'PayslipAdjustmentsResponseDTO':
        if adjustment.adjustment_id is None:
            raise ValueError('Cannot create a response DTO without a payslip adjustment ID')
        return cls(adjustment.adjustment_id, adjustment.payslip_id, adjustment.adjustment_type, adjustment.amount, adjustment.reason, adjustment.created_by, adjustment.created_at, adjustment.updated_at)
