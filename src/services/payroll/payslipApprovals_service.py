from typing import List, Optional

from src.services.validation import validate_record

from src.models.payroll.PayslipApprovals import PayslipApprovals
from src.repository.payroll.payslipApprovals_repository import PayslipApprovalsRepository
from src.dto.payroll.PayslipApprovals_dto import (
    PayslipApprovalsCreateDTO,
    PayslipApprovalsUpdateDTO,
    PayslipApprovalsResponseDTO
)


class PayslipApprovalsService:
    def __init__(self, repository: PayslipApprovalsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payslipapprovals_data(dto: PayslipApprovalsCreateDTO) -> PayslipApprovals:
        record = PayslipApprovals(
            payslip_id=dto.payslip_id,
            approved_by=dto.approved_by,
            approval_status=dto.approval_status,
            approved_at=dto.approved_at,
            comments=dto.comments
        )
        validate_record(record, required_fields=('payslip_id', 'approved_by', 'approval_status'), enums={'approval_status': {'APPROVED', 'PENDING', 'REJECTED'}}, lengths={'approval_status': 30, 'comments': 500})
        return record

    def create_payslip_approvals(self, dto: PayslipApprovalsCreateDTO) -> int:
        record = self._validate_payslipapprovals_data(dto)
        return self._repository.create(record)
    def get_payslip_approvals(self, record_id: int) -> Optional[PayslipApprovalsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayslipApprovalsResponseDTO.from_payslip_approvals(record)
    def get_all_payslip_approvals(self) -> List[PayslipApprovalsResponseDTO]:
        return [PayslipApprovalsResponseDTO.from_payslip_approvals(record) for record in self._repository.get_all()]
    def update_payslip_approvals(self, dto: PayslipApprovalsUpdateDTO) -> bool:
        record = PayslipApprovals(
            approval_id=dto.approval_id,
            payslip_id=dto.payslip_id,
            approved_by=dto.approved_by,
            approval_status=dto.approval_status,
            approved_at=dto.approved_at,
            comments=dto.comments
        )
        validate_record(record, required_fields=('payslip_id', 'approved_by', 'approval_status'), enums={'approval_status': {'APPROVED', 'PENDING', 'REJECTED'}}, lengths={'approval_status': 30, 'comments': 500})
        return self._repository.update(record)

    def delete_payslip_approvals(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
