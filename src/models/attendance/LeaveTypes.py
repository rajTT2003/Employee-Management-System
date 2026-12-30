from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class LeaveTypes:
    company_id: int
    leave_name: str
    leave_type_id: Optional[int] = None
    is_paid: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Leave Name: {self.leave_name} paid is {self.is_paid}'
