from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.payroll.PayslipApprovals import PayslipApprovals

@dataclass(frozen=True)
class PayslipApprovalsCreateDTO:
    payslip_id: int
    approved_by: int
    approval_status: str
    approved_at: Optional[datetime] = None
    comments: Optional[str] = None

@dataclass(frozen=True)
class PayslipApprovalsUpdateDTO:
    approval_id: int
    payslip_id: int
    approved_by: int
    approval_status: str
    approved_at: Optional[datetime]
    comments: Optional[str]

@dataclass(frozen=True)
class PayslipApprovalsResponseDTO:
    approval_id: int
    payslip_id: int
    approved_by: int
    approval_status: str
    approved_at: Optional[datetime]
    comments: Optional[str]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_payslip_approvals(cls, approval: PayslipApprovals) -> 'PayslipApprovalsResponseDTO':
        if approval.approval_id is None:
            raise ValueError('Cannot create a response DTO without a payslip approval ID')
        return cls(approval.approval_id, approval.payslip_id, approval.approved_by, approval.approval_status, approval.approved_at, approval.comments, approval.created_at, approval.updated_at)
