from typing import List, Optional

from src.services.validation import validate_record

from src.models.payroll.Payslips import Payslips
from src.repository.payroll.payslips_repository import PayslipsRepository
from src.dto.payroll.Payslips_dto import (
    PayslipsCreateDTO,
    PayslipsUpdateDTO,
    PayslipsResponseDTO
)


class PayslipsService:
    def __init__(self, repository: PayslipsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payslips_data(dto: PayslipsCreateDTO) -> Payslips:
        record = Payslips(
            payroll_run_id=dto.payroll_run_id,
            employee_id=dto.employee_id,
            currency_code=dto.currency_code
        )
        validate_record(record, required_fields=('payroll_run_id', 'employee_id', 'currency_code'), enums={'status': {'APPROVED', 'DRAFT', 'FINALIZED', 'PENDING', 'VOIDED'}}, lengths={'currency_code': 3, 'status': 30}, minimums={'gross_pay': 0.0, 'net_pay': 0.0, 'taxable_income': 0.0, 'total_deductions': 0.0})
        return record

    def create_payslips(self, dto: PayslipsCreateDTO) -> int:
        record = self._validate_payslips_data(dto)
        return self._repository.create(record)

    def approve_payslip(self, payslip_id: int) -> bool:
        payslip = self._repository.get_by_id(payslip_id)
        if payslip is None:
            return False
        payslip.status = 'APPROVED'
        return self._repository.update(payslip)

    def finalize_payslip(self, payslip_id: int) -> bool:
        payslip = self._repository.get_by_id(payslip_id)
        if payslip is None:
            return False
        if payslip.status != 'APPROVED':
            raise ValueError('Only approved payslips can be finalized.')
        payslip.status = 'FINALIZED'
        return self._repository.update(payslip)

    def void_payslip(self, payslip_id: int) -> bool:
        payslip = self._repository.get_by_id(payslip_id)
        if payslip is None:
            return False
        if payslip.status == 'VOIDED':
            return False
        payslip.status = 'VOIDED'
        return self._repository.update(payslip)
    def get_payslips(self, record_id: int) -> Optional[PayslipsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayslipsResponseDTO.from_payslips(record)
    def get_all_payslips(self) -> List[PayslipsResponseDTO]:
        return [PayslipsResponseDTO.from_payslips(record) for record in self._repository.get_all()]
    def update_payslips(self, dto: PayslipsUpdateDTO) -> bool:
        record = Payslips(
            payslip_id=dto.payslip_id,
            payroll_run_id=dto.payroll_run_id,
            employee_id=dto.employee_id,
            currency_code=dto.currency_code,
            gross_pay=dto.gross_pay,
            total_deductions=dto.total_deductions,
            net_pay=dto.net_pay,
            taxable_income=dto.taxable_income,
            status=dto.status,
            calculated_at=dto.calculated_at
        )
        validate_record(record, required_fields=('payroll_run_id', 'employee_id', 'currency_code'), enums={'status': {'APPROVED', 'DRAFT', 'FINALIZED', 'PENDING', 'VOIDED'}}, lengths={'currency_code': 3, 'status': 30}, minimums={'gross_pay': 0.0, 'net_pay': 0.0, 'taxable_income': 0.0, 'total_deductions': 0.0})
        return self._repository.update(record)

    def delete_payslips(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
