from dataclasses import dataclass
from datetime import datetime, time
from typing import Optional


@dataclass
class WorkScheduleBreaks:
    schedule_id: int
    break_name: str
    break_start_time: time
    break_end_time: time
    schedule_break_id: Optional[int] = None
    is_paid: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Break: {self.break_name} Starts: {self.break_start_time} Ends: {self.break_end_time}'
