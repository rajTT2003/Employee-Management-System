from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class PayrollSettings:
    company_id: int
    setting_name: str
    payroll_setting_id: Optional[int] = None
    setting_value: Optional[str] = None
    updated_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
