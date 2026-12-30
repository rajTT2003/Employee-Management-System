from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class AttendanceRecords:
    employee_id: int
    attendance_date: date
    attendance_status: str
    attendance_id: Optional[int] = None
    clock_in: Optional[datetime] = None
    clock_out: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self) -> str:
        return f'Employee {self.employee_id} attends work on {self.attendance_date}'
