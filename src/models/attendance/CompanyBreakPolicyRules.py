from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class CompanyBreakPolicyRules:
    break_policy_id: int
    minimum_work_minutes: int
    break_minutes: int
    maximum_work_minutes: Optional[int] = None
    break_policy_rule_id: Optional[int] = None
    is_paid: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self):
        return f'Break Policy Rule: {self.break_policy_rule_id} Break Minutes: {self.break_minutes}'
