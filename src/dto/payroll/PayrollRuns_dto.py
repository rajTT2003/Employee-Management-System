from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.payroll.PayrollRuns import PayrollRuns

@dataclass(frozen=True)
class PayrollRunsCreateDTO:
    company_id: int
    period_id: int
    run_number: int
    run_type: str = 'REGULAR'

@dataclass(frozen=True)
class PayrollRunsUpdateDTO:
    payroll_run_id: int
    company_id: int
    period_id: int
    run_number: int
    run_type: str
    status: str
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    processed_by: Optional[int]

@dataclass(frozen=True)
class PayrollRunsResponseDTO:
    payroll_run_id: int
    company_id: int
    period_id: int
    run_number: int
    run_type: str
    status: str
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    processed_by: Optional[int]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_payroll_runs(cls, run: PayrollRuns) -> 'PayrollRunsResponseDTO':
        if run.payroll_run_id is None:
            raise ValueError('Cannot create a response DTO without a payroll run ID')
        return cls(run.payroll_run_id, run.company_id, run.period_id, run.run_number, run.run_type, run.status, run.started_at, run.completed_at, run.processed_by, run.created_at, run.updated_at)
