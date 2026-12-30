from dataclasses import dataclass
from decimal import Decimal
from datetime import date, datetime
from typing import Optional
from src.models.hr.EmployeeCompensations import EmployeeCompensations

@dataclass(frozen=True)
class EmployeeCompensationsCreateDTO:
    employee_id: int
    pay_type: str
    base_rate: Decimal
    pay_frequency_id: int
    effective_from: date
    currency_code: str = 'JMD'
    effective_to: Optional[date] = None

@dataclass(frozen=True)
class EmployeeCompensationsUpdateDTO:
    compensation_id: int
    employee_id: int
    pay_type: str
    base_rate: Decimal
    pay_frequency_id: int
    currency_code: str
    effective_from: date
    effective_to: Optional[date]

@dataclass(frozen=True)
class EmployeeCompensationsResponseDTO:
    compensation_id: int
    employee_id: int
    pay_type: str
    base_rate: Decimal
    pay_frequency_id: int
    currency_code: str
    effective_from: date
    effective_to: Optional[date]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_employee_compensations(cls, compensation: EmployeeCompensations) -> 'EmployeeCompensationsResponseDTO':
        if compensation.compensation_id is None:
            raise ValueError('Cannot create a response DTO without an employee compensation ID')
        return cls(compensation.compensation_id, compensation.employee_id, compensation.pay_type, compensation.base_rate, compensation.pay_frequency_id, compensation.currency_code, compensation.effective_from, compensation.effective_to, compensation.created_at, compensation.updated_at)
