from dataclasses import dataclass
from decimal import Decimal
from datetime import date, datetime
from typing import Optional
from src.models.hr.EmployeeAllowances import EmployeeAllowances

@dataclass(frozen=True)
class EmployeeAllowancesCreateDTO:
    employee_id: int
    earning_type_id: int
    amount: Decimal
    frequency: str
    start_date: date
    end_date: Optional[date] = None
    is_active: bool = True

@dataclass(frozen=True)
class EmployeeAllowancesUpdateDTO:
    employee_allowance_id: int
    employee_id: int
    earning_type_id: int
    amount: Decimal
    frequency: str
    start_date: date
    end_date: Optional[date]
    is_active: bool

@dataclass(frozen=True)
class EmployeeAllowancesResponseDTO:
    employee_allowance_id: int
    employee_id: int
    earning_type_id: int
    amount: Decimal
    frequency: str
    start_date: date
    end_date: Optional[date]
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_employee_allowances(cls, allowance: EmployeeAllowances) -> 'EmployeeAllowancesResponseDTO':
        if allowance.employee_allowance_id is None:
            raise ValueError('Cannot create a response DTO without an employee allowance ID')
        return cls(allowance.employee_allowance_id, allowance.employee_id, allowance.earning_type_id, allowance.amount, allowance.frequency, allowance.start_date, allowance.end_date, allowance.is_active, allowance.created_at, allowance.updated_at)
