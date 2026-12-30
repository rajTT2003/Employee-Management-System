from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime, time
from typing import Optional


@dataclass
class WorkSchedules:
    company_id: int
    schedule_name: str
    start_time: time
    end_time: time
    hours_per_day: Decimal
    schedule_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Shedule: {self.schedule_name} Start time: {self.start_time} End time: {self.end_time}'
