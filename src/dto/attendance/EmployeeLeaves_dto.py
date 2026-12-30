from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

from src.models.attendance.EmployeeLeaves import EmployeeLeaves


@dataclass(frozen=True)
class EmployeeLeavesCreateDTO:
    employee_id: int
    leave_type_id: int
    start_date: date
    end_date: date
    status: str = 'PENDING'
    approved_by: Optional[int] = None
    approved_at: Optional[datetime] = None
    reason: Optional[str] = None


@dataclass(frozen=True)
class EmployeeLeavesUpdateDTO:
    employee_leave_id: int
    employee_id: int
    leave_type_id: int
    start_date: date
    end_date: date
    status: str
    approved_by: Optional[int]
    approved_at: Optional[datetime]
    reason: Optional[str]

@dataclass(frozen=True)
class EmployeeLeavesResponseDTO:
    employee_leave_id: int
    employee_id: int
    leave_type_id: int
    start_date: date
    end_date: date
    status: str
    approved_by: Optional[int]
    approved_at: Optional[datetime]
    reason: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_employee_leaves(cls, employee_leave: EmployeeLeaves) -> 'EmployeeLeavesResponseDTO':
        if employee_leave.employee_leave_id is None:
            raise ValueError('Cannot create a response DTO without an employee leave ID')

        return cls(
            employee_leave_id=employee_leave.employee_leave_id,
            employee_id=employee_leave.employee_id,
            leave_type_id=employee_leave.leave_type_id,
            start_date=employee_leave.start_date,
            end_date=employee_leave.end_date,
            status=employee_leave.status,
            approved_by=employee_leave.approved_by,
            approved_at=employee_leave.approved_at,
            reason=employee_leave.reason,
            created_at=employee_leave.created_at,
            updated_at=employee_leave.updated_at
        )
