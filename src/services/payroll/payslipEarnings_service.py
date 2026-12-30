from typing import List, Optional

from src.services.validation import validate_record

from src.models.payroll.PayslipEarnings import PayslipEarnings
from src.repository.payroll.payslipEarnings_repository import PayslipEarningsRepository
from src.dto.payroll.PayslipEarnings_dto import (
    PayslipEarningsCreateDTO,
    PayslipEarningsUpdateDTO,
    PayslipEarningsResponseDTO
)


class PayslipEarningsService:
    def __init__(self, repository: PayslipEarningsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payslipearnings_data(dto: PayslipEarningsCreateDTO) -> PayslipEarnings:
        record = PayslipEarnings(
            payslip_id=dto.payslip_id,
            earning_type_id=dto.earning_type_id,
            description=dto.description,
            amount_earned=dto.amount_earned,
            quantity=dto.quantity,
            rate_applied=dto.rate_applied,
            is_taxable=dto.is_taxable
        )
        validate_record(record, required_fields=('payslip_id', 'earning_type_id', 'description', 'amount_earned', 'quantity', 'rate_applied', 'is_taxable'), lengths={'description': 200}, minimums={'amount_earned': 0.0, 'quantity': 0.0, 'rate_applied': 0.0})
        return record

    def create_payslip_earnings(self, dto: PayslipEarningsCreateDTO) -> int:
        record = self._validate_payslipearnings_data(dto)
        return self._repository.create(record)
    def get_payslip_earnings(self, record_id: int) -> Optional[PayslipEarningsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayslipEarningsResponseDTO.from_payslip_earnings(record)
    def get_all_payslip_earnings(self) -> List[PayslipEarningsResponseDTO]:
        return [PayslipEarningsResponseDTO.from_payslip_earnings(record) for record in self._repository.get_all()]
    def update_payslip_earnings(self, dto: PayslipEarningsUpdateDTO) -> bool:
        record = PayslipEarnings(
            slip_earning_id=dto.slip_earning_id,
            payslip_id=dto.payslip_id,
            earning_type_id=dto.earning_type_id,
            description=dto.description,
            quantity=dto.quantity,
            rate_applied=dto.rate_applied,
            amount_earned=dto.amount_earned,
            is_taxable=dto.is_taxable
        )
        validate_record(record, required_fields=('payslip_id', 'earning_type_id', 'description', 'amount_earned', 'quantity', 'rate_applied', 'is_taxable'), lengths={'description': 200}, minimums={'amount_earned': 0.0, 'quantity': 0.0, 'rate_applied': 0.0})
        return self._repository.update(record)

    def delete_payslip_earnings(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
