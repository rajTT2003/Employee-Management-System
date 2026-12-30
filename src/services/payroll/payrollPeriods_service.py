from typing import List, Optional

from src.services.validation import validate_record

from src.models.payroll.PayrollPeriods import PayrollPeriods
from src.repository.payroll.payrollPeriods_repository import PayrollPeriodsRepository
from src.dto.payroll.PayrollPeriods_dto import (
    PayrollPeriodsCreateDTO,
    PayrollPeriodsUpdateDTO,
    PayrollPeriodsResponseDTO
)


class PayrollPeriodsService:
    def __init__(self, repository: PayrollPeriodsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payrollperiods_data(dto: PayrollPeriodsCreateDTO) -> PayrollPeriods:
        record = PayrollPeriods(
            company_id=dto.company_id,
            pay_frequency_id=dto.pay_frequency_id,
            period_start=dto.period_start,
            period_end=dto.period_end,
            payment_date=dto.payment_date,
            status=dto.status
        )
        validate_record(record, required_fields=('company_id', 'pay_frequency_id', 'period_start', 'period_end', 'payment_date', 'status'), enums={'status': {'CANCELLED', 'CLOSED', 'OPEN', 'PROCESSING'}}, lengths={'status': 30})
        return record

    def create_payroll_periods(self, dto: PayrollPeriodsCreateDTO) -> int:
        record = self._validate_payrollperiods_data(dto)
        return self._repository.create(record)
    def get_payroll_periods(self, record_id: int) -> Optional[PayrollPeriodsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayrollPeriodsResponseDTO.from_payroll_periods(record)
    def get_all_payroll_periods(self) -> List[PayrollPeriodsResponseDTO]:
        return [PayrollPeriodsResponseDTO.from_payroll_periods(record) for record in self._repository.get_all()]
    def update_payroll_periods(self, dto: PayrollPeriodsUpdateDTO) -> bool:
        record = PayrollPeriods(
            period_id=dto.period_id,
            company_id=dto.company_id,
            pay_frequency_id=dto.pay_frequency_id,
            period_start=dto.period_start,
            period_end=dto.period_end,
            payment_date=dto.payment_date,
            status=dto.status
        )
        validate_record(record, required_fields=('company_id', 'pay_frequency_id', 'period_start', 'period_end', 'payment_date', 'status'), enums={'status': {'CANCELLED', 'CLOSED', 'OPEN', 'PROCESSING'}}, lengths={'status': 30})
        return self._repository.update(record)

    def delete_payroll_periods(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
