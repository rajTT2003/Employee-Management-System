from dataclasses import dataclass
from decimal import Decimal
from datetime import date, datetime
from typing import Optional


@dataclass
class Timesheets:
    employee_id: int
    work_date: date
    hours_worked: Decimal
    timesheet_id: Optional[int] = None
    earning_type_id: Optional[int] = None
    clock_in: Optional[datetime] = None
    clock_out: Optional[datetime] = None
    break_minutes: int = 0
    status: str = 'PENDING'
    approved_by: Optional[int] = None
    approved_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    schedule_id: Optional[int] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Employee: {self.employee_id} In: {self.clock_in} Out: {self.clock_out}'
