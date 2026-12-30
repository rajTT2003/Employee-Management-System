from typing import List, Optional

from src.services.validation import validate_record

from src.models.payroll.PayslipPayments import PayslipPayments
from src.repository.payroll.payslipPayments_repository import PayslipPaymentsRepository
from src.dto.payroll.PayslipPayments_dto import (
    PayslipPaymentsCreateDTO,
    PayslipPaymentsUpdateDTO,
    PayslipPaymentsResponseDTO
)


class PayslipPaymentsService:
    def __init__(self, repository: PayslipPaymentsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payslippayments_data(dto: PayslipPaymentsCreateDTO) -> PayslipPayments:
        record = PayslipPayments(
            payslip_id=dto.payslip_id,
            amount=dto.amount,
            payment_method=dto.payment_method,
            payment_date=dto.payment_date,
            payment_reference=dto.payment_reference,
            status=dto.status
        )
        validate_record(record, required_fields=('payslip_id', 'amount', 'payment_method', 'payment_date', 'status'), enums={'status': {'FAILED', 'PAID', 'PENDING', 'PROCESSING', 'REVERSED'}}, lengths={'payment_method': 30, 'payment_reference': 150, 'status': 30}, minimums={'amount': 0.0})
        return record

    def create_payslip_payments(self, dto: PayslipPaymentsCreateDTO) -> int:
        record = self._validate_payslippayments_data(dto)
        return self._repository.create(record)
    def get_payslip_payments(self, record_id: int) -> Optional[PayslipPaymentsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayslipPaymentsResponseDTO.from_payslip_payments(record)
    def get_all_payslip_payments(self) -> List[PayslipPaymentsResponseDTO]:
        return [PayslipPaymentsResponseDTO.from_payslip_payments(record) for record in self._repository.get_all()]
    def update_payslip_payments(self, dto: PayslipPaymentsUpdateDTO) -> bool:
        record = PayslipPayments(
            payment_id=dto.payment_id,
            payslip_id=dto.payslip_id,
            amount=dto.amount,
            payment_method=dto.payment_method,
            payment_reference=dto.payment_reference,
            payment_date=dto.payment_date,
            status=dto.status
        )
        validate_record(record, required_fields=('payslip_id', 'amount', 'payment_method', 'payment_date', 'status'), enums={'status': {'FAILED', 'PAID', 'PENDING', 'PROCESSING', 'REVERSED'}}, lengths={'payment_method': 30, 'payment_reference': 150, 'status': 30}, minimums={'amount': 0.0})
        return self._repository.update(record)

    def delete_payslip_payments(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
