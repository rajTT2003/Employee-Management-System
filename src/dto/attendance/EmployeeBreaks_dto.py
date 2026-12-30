from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from src.models.attendance.EmployeeBreaks import EmployeeBreaks


@dataclass(frozen=True)
class EmployeeBreaksCreateDTO:
    timesheet_id: int
    break_start: datetime
    schedule_break_id: Optional[int] = None
    break_end: Optional[datetime] = None
    break_minutes: Optional[int] = None
    is_paid: bool = False


@dataclass(frozen=True)
class EmployeeBreaksUpdateDTO:
    break_id: int
    timesheet_id: int
    schedule_break_id: Optional[int]
    break_start: datetime
    break_end: Optional[datetime]
    break_minutes: Optional[int]
    is_paid: bool

@dataclass(frozen=True)
class EmployeeBreaksResponseDTO:
    break_id: int
    timesheet_id: int
    schedule_break_id: Optional[int]
    break_start: datetime
    break_end: Optional[datetime]
    break_minutes: Optional[int]
    is_paid: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_employee_breaks(cls, employee_break: EmployeeBreaks) -> 'EmployeeBreaksResponseDTO':
        if employee_break.break_id is None:
            raise ValueError('Cannot create a response DTO without an employee break ID')

        return cls(
            break_id=employee_break.break_id,
            timesheet_id=employee_break.timesheet_id,
            schedule_break_id=employee_break.schedule_break_id,
            break_start=employee_break.break_start,
            break_end=employee_break.break_end,
            break_minutes=employee_break.break_minutes,
            is_paid=employee_break.is_paid,
            created_at=employee_break.created_at,
            updated_at=employee_break.updated_at
        )
