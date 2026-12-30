from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional
from src.models.payroll.PayrollPeriods import PayrollPeriods

@dataclass(frozen=True)
class PayrollPeriodsCreateDTO:
    company_id: int
    pay_frequency_id: int
    period_start: date
    period_end: date
    payment_date: date
    status: str = 'OPEN'

@dataclass(frozen=True)
class PayrollPeriodsUpdateDTO:
    period_id: int
    company_id: int
    pay_frequency_id: int
    period_start: date
    period_end: date
    payment_date: date
    status: str

@dataclass(frozen=True)
class PayrollPeriodsResponseDTO:
    period_id: int
    company_id: int
    pay_frequency_id: int
    period_start: date
    period_end: date
    payment_date: date
    status: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_payroll_periods(cls, period: PayrollPeriods) -> 'PayrollPeriodsResponseDTO':
        if period.period_id is None:
            raise ValueError('Cannot create a response DTO without a payroll period ID')
        return cls(period.period_id, period.company_id, period.pay_frequency_id, period.period_start, period.period_end, period.payment_date, period.status, period.created_at, period.updated_at)
