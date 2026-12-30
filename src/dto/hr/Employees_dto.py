from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional
from src.models.hr.Employees import Employees

@dataclass(frozen=True)
class EmployeesCreateDTO:
    company_id: int
    employee_number: str
    first_name: str
    last_name: str
    hire_date: date
    branch_id: Optional[int] = None
    address_id: Optional[int] = None
    email: Optional[str] = None
    termination_date: Optional[date] = None
    employment_status: str = 'ACTIVE'

@dataclass(frozen=True)
class EmployeesUpdateDTO:
    employee_id: int
    company_id: int
    branch_id: Optional[int]
    address_id: Optional[int]
    employee_number: str
    first_name: str
    last_name: str
    email: Optional[str]
    hire_date: date
    termination_date: Optional[date]
    employment_status: str

@dataclass(frozen=True)
class EmployeesResponseDTO:
    employee_id: int
    company_id: int
    branch_id: Optional[int]
    address_id: Optional[int]
    employee_number: str
    first_name: str
    last_name: str
    email: Optional[str]
    hire_date: date
    termination_date: Optional[date]
    employment_status: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_employees(cls, employee: Employees) -> 'EmployeesResponseDTO':
        if employee.employee_id is None:
            raise ValueError('Cannot create a response DTO without an employee ID')
        return cls(employee.employee_id, employee.company_id, employee.branch_id, employee.address_id, employee.employee_number, employee.first_name, employee.last_name, employee.email, employee.hire_date, employee.termination_date, employee.employment_status, employee.created_at, employee.updated_at)
