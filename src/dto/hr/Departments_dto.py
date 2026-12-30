from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.hr.Departments import Departments

@dataclass(frozen=True)
class DepartmentsCreateDTO:
    company_id: int
    department_name: str

@dataclass(frozen=True)
class DepartmentsUpdateDTO:
    department_id: int
    company_id: int
    department_name: str

@dataclass(frozen=True)
class DepartmentsResponseDTO:
    department_id: int
    company_id: int
    department_name: str
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_departments(cls, department: Departments) -> 'DepartmentsResponseDTO':
        if department.department_id is None:
            raise ValueError('Cannot create a response DTO without a department ID')
        return cls(department.department_id, department.company_id, department.department_name, department.created_at, department.updated_at)
