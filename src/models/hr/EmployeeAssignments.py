from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class EmployeeAssignments:
    employee_id: int
    branch_id: int
    effective_from: date
    assignment_id: Optional[int] = None
    department_id: Optional[int] = None
    position_id: Optional[int] = None
    effective_to: Optional[date] = None
    is_primary: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
