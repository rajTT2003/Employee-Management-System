from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

from src.models.attendance.Timesheets import Timesheets


@dataclass(frozen=True)
class TimesheetsCreateDTO:
    employee_id: int
    work_date: date
    earning_type_id: Optional[int] = None
    schedule_id: Optional[int] = None
    clock_in: Optional[datetime] = None
    clock_out: Optional[datetime] = None
    break_minutes: int = 0
    hours_worked: float = 0


@dataclass(frozen=True)
class TimesheetsUpdateDTO:
    timesheet_id: int
    employee_id: int
    work_date: date
    earning_type_id: Optional[int]
    schedule_id: Optional[int]
    clock_in: Optional[datetime]
    clock_out: Optional[datetime]
    break_minutes: int
    hours_worked: float
    status: str
    approved_by: Optional[int]
    approved_at: Optional[datetime]

@dataclass(frozen=True)
class TimesheetsResponseDTO:
    timesheet_id: int
    employee_id: int
    work_date: date
    earning_type_id: Optional[int]
    schedule_id: Optional[int]
    clock_in: Optional[datetime]
    clock_out: Optional[datetime]
    break_minutes: int
    hours_worked: float
    status: str
    approved_by: Optional[int]
    approved_at: Optional[datetime]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_timesheets(cls, timesheet: Timesheets) -> 'TimesheetsResponseDTO':
        if timesheet.timesheet_id is None:
            raise ValueError('Cannot create a response DTO without a timesheet ID')

        return cls(
            timesheet_id=timesheet.timesheet_id,
            employee_id=timesheet.employee_id,
            work_date=timesheet.work_date,
            earning_type_id=timesheet.earning_type_id,
            schedule_id=timesheet.schedule_id,
            clock_in=timesheet.clock_in,
            clock_out=timesheet.clock_out,
            break_minutes=timesheet.break_minutes,
            hours_worked=timesheet.hours_worked,
            status=timesheet.status,
            approved_by=timesheet.approved_by,
            approved_at=timesheet.approved_at,
            created_at=timesheet.created_at,
            updated_at=timesheet.updated_at
        )
