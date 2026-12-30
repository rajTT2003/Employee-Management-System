from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class Employees:
    company_id: int
    employee_number: str
    first_name: str
    last_name: str
    hire_date: date
    employment_status: str
    employee_id: Optional[int] = None
    branch_id: Optional[int] = None
    address_id: Optional[int] = None
    email: Optional[str] = None
    termination_date: Optional[date] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
