from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional
from src.models.hr.EmployeeAssignments import EmployeeAssignments

@dataclass(frozen=True)
class EmployeeAssignmentsCreateDTO:
    employee_id: int
    branch_id: int
    effective_from: date
    department_id: Optional[int] = None
    position_id: Optional[int] = None
    effective_to: Optional[date] = None
    is_primary: bool = True

@dataclass(frozen=True)
class EmployeeAssignmentsUpdateDTO:
    assignment_id: int
    employee_id: int
    branch_id: int
    department_id: Optional[int]
    position_id: Optional[int]
    effective_from: date
    effective_to: Optional[date]
    is_primary: bool

@dataclass(frozen=True)
class EmployeeAssignmentsResponseDTO:
    assignment_id: int
    employee_id: int
    branch_id: int
    department_id: Optional[int]
    position_id: Optional[int]
    effective_from: date
    effective_to: Optional[date]
    is_primary: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_employee_assignments(cls, assignment: EmployeeAssignments) -> 'EmployeeAssignmentsResponseDTO':
        if assignment.assignment_id is None:
            raise ValueError('Cannot create a response DTO without an employee assignment ID')
        return cls(assignment.assignment_id, assignment.employee_id, assignment.branch_id, assignment.department_id, assignment.position_id, assignment.effective_from, assignment.effective_to, assignment.is_primary, assignment.created_at, assignment.updated_at)
