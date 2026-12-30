from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional
from src.models.payroll.PayslipEarnings import PayslipEarnings

@dataclass(frozen=True)
class PayslipEarningsCreateDTO:
    payslip_id: int
    earning_type_id: int
    description: str
    amount_earned: Decimal
    quantity: Decimal = Decimal('1')
    rate_applied: Decimal = Decimal('0')
    is_taxable: bool = True

@dataclass(frozen=True)
class PayslipEarningsUpdateDTO:
    slip_earning_id: int
    payslip_id: int
    earning_type_id: int
    description: str
    quantity: Decimal
    rate_applied: Decimal
    amount_earned: Decimal
    is_taxable: bool

@dataclass(frozen=True)
class PayslipEarningsResponseDTO:
    slip_earning_id: int
    payslip_id: int
    earning_type_id: int
    description: str
    quantity: Decimal
    rate_applied: Decimal
    amount_earned: Decimal
    is_taxable: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_payslip_earnings(cls, earning: PayslipEarnings) -> 'PayslipEarningsResponseDTO':
        if earning.slip_earning_id is None:
            raise ValueError('Cannot create a response DTO without a payslip earning ID')
        return cls(earning.slip_earning_id, earning.payslip_id, earning.earning_type_id, earning.description, earning.quantity, earning.rate_applied, earning.amount_earned, earning.is_taxable, earning.created_at, earning.updated_at)
