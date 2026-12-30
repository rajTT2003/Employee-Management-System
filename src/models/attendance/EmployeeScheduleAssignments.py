from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class EmployeeScheduleAssignments:
    employee_id: int
    schedule_id: int
    effective_from: date
    employee_schedule_assignment_id: Optional[int] = None
    effective_to: Optional[date] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Employee: {self.employee_id} works on {self.schedule_id}'
