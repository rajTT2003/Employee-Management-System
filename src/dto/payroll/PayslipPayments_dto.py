from dataclasses import dataclass
from decimal import Decimal
from datetime import date, datetime
from typing import Optional
from src.models.payroll.PayslipPayments import PayslipPayments

@dataclass(frozen=True)
class PayslipPaymentsCreateDTO:
    payslip_id: int
    amount: Decimal
    payment_method: str
    payment_date: date
    payment_reference: Optional[str] = None
    status: str = 'PENDING'

@dataclass(frozen=True)
class PayslipPaymentsUpdateDTO:
    payment_id: int
    payslip_id: int
    amount: Decimal
    payment_method: str
    payment_reference: Optional[str]
    payment_date: date
    status: str

@dataclass(frozen=True)
class PayslipPaymentsResponseDTO:
    payment_id: int
    payslip_id: int
    amount: Decimal
    payment_method: str
    payment_reference: Optional[str]
    payment_date: date
    status: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_payslip_payments(cls, payment: PayslipPayments) -> 'PayslipPaymentsResponseDTO':
        if payment.payment_id is None:
            raise ValueError('Cannot create a response DTO without a payslip payment ID')
        return cls(payment.payment_id, payment.payslip_id, payment.amount, payment.payment_method, payment.payment_reference, payment.payment_date, payment.status, payment.created_at, payment.updated_at)
