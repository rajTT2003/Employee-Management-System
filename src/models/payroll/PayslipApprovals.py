from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class PayslipApprovals:
    payslip_id: int
    approved_by: int
    approval_status: str
    approval_id: Optional[int] = None
    approved_at: Optional[datetime] = None
    comments: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
