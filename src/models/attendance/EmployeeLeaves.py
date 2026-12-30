from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class EmployeeLeaves:
    employee_id: int
    leave_type_id: int
    start_date: date
    end_date: date
    employee_leave_id: Optional[int] = None
    status: str = 'PENDING'
    approved_by: Optional[int] = None
    approved_at: Optional[datetime] = None
    reason: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Employee {self.employee_id} leaves starts on {self.start_date}'
