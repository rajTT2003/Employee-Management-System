from typing import List, Optional

from src.services.validation import validate_record

from src.models.payroll.PayslipAdjustments import PayslipAdjustments
from src.repository.payroll.payslipAdjustments_repository import PayslipAdjustmentsRepository
from src.dto.payroll.PayslipAdjustments_dto import (
    PayslipAdjustmentsCreateDTO,
    PayslipAdjustmentsUpdateDTO,
    PayslipAdjustmentsResponseDTO
)


class PayslipAdjustmentsService:
    def __init__(self, repository: PayslipAdjustmentsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payslipadjustments_data(dto: PayslipAdjustmentsCreateDTO) -> PayslipAdjustments:
        record = PayslipAdjustments(
            payslip_id=dto.payslip_id,
            adjustment_type=dto.adjustment_type,
            amount=dto.amount,
            reason=dto.reason,
            created_by=dto.created_by
        )
        validate_record(record, required_fields=('payslip_id', 'adjustment_type', 'amount', 'reason', 'created_by'), enums={'adjustment_type': {'CORRECTION', 'DEDUCTION', 'EARNING'}}, lengths={'adjustment_type': 30, 'reason': 500}, minimums={'amount': 0.0})
        return record

    def create_payslip_adjustments(self, dto: PayslipAdjustmentsCreateDTO) -> int:
        record = self._validate_payslipadjustments_data(dto)
        return self._repository.create(record)
    def get_payslip_adjustments(self, record_id: int) -> Optional[PayslipAdjustmentsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayslipAdjustmentsResponseDTO.from_payslip_adjustments(record)
    def get_all_payslip_adjustments(self) -> List[PayslipAdjustmentsResponseDTO]:
        return [PayslipAdjustmentsResponseDTO.from_payslip_adjustments(record) for record in self._repository.get_all()]
    def update_payslip_adjustments(self, dto: PayslipAdjustmentsUpdateDTO) -> bool:
        record = PayslipAdjustments(
            adjustment_id=dto.adjustment_id,
            payslip_id=dto.payslip_id,
            adjustment_type=dto.adjustment_type,
            amount=dto.amount,
            reason=dto.reason,
            created_by=dto.created_by
        )
        validate_record(record, required_fields=('payslip_id', 'adjustment_type', 'amount', 'reason', 'created_by'), enums={'adjustment_type': {'CORRECTION', 'DEDUCTION', 'EARNING'}}, lengths={'adjustment_type': 30, 'reason': 500}, minimums={'amount': 0.0})
        return self._repository.update(record)

    def delete_payslip_adjustments(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
