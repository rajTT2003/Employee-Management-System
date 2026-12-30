from dataclasses import dataclass
from decimal import Decimal
from datetime import date, datetime
from typing import Optional
from src.models.hr.EmployeeDeductions import EmployeeDeductions

@dataclass(frozen=True)
class EmployeeDeductionsCreateDTO:
    employee_id: int
    deduction_type_id: int
    amount_or_rate: Decimal
    frequency: str
    start_date: date
    end_date: Optional[date] = None
    is_active: bool = True

@dataclass(frozen=True)
class EmployeeDeductionsUpdateDTO:
    employee_deduction_id: int
    employee_id: int
    deduction_type_id: int
    amount_or_rate: Decimal
    frequency: str
    start_date: date
    end_date: Optional[date]
    is_active: bool

@dataclass(frozen=True)
class EmployeeDeductionsResponseDTO:
    employee_deduction_id: int
    employee_id: int
    deduction_type_id: int
    amount_or_rate: Decimal
    frequency: str
    start_date: date
    end_date: Optional[date]
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_employee_deductions(cls, deduction: EmployeeDeductions) -> 'EmployeeDeductionsResponseDTO':
        if deduction.employee_deduction_id is None:
            raise ValueError('Cannot create a response DTO without an employee deduction ID')
        return cls(deduction.employee_deduction_id, deduction.employee_id, deduction.deduction_type_id, deduction.amount_or_rate, deduction.frequency, deduction.start_date, deduction.end_date, deduction.is_active, deduction.created_at, deduction.updated_at)
