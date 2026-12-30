from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class PayrollRuns:
    company_id: int
    period_id: int
    run_number: int
    payroll_run_id: Optional[int] = None
    run_type: str = 'REGULAR'
    status: str = 'PENDING'
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    processed_by: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
