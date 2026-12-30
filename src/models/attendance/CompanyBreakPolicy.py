from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

@dataclass
class CompanyBreakPolicy:
    company_id: int
    policy_name: str
    effective_from: date
    break_policy_id: Optional[int] = None
    effective_to: Optional[date] = None
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Policy: {self.policy_name} Effective from: {self.effective_from}'