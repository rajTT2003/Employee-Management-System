from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class EmployeeBreaks:
    timesheet_id: int
    break_start: datetime
    break_id: Optional[int] = None
    schedule_break_id: Optional[int] = None
    break_end: Optional[datetime] = None
    is_paid: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Break: {self.break_id} starts: {self.break_start} ends: {self.break_end}'
