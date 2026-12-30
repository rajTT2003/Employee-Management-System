from typing import List, Optional

from src.services.validation import validate_record

from src.models.payroll.PayslipStatutoryDeductions import PayslipStatutoryDeductions
from src.repository.payroll.payslipStatutoryDeductions_repository import PayslipStatutoryDeductionsRepository
from src.dto.payroll.PayslipStatutoryDeductions_dto import (
    PayslipStatutoryDeductionsCreateDTO,
    PayslipStatutoryDeductionsUpdateDTO,
    PayslipStatutoryDeductionsResponseDTO
)


class PayslipStatutoryDeductionsService:
    def __init__(self, repository: PayslipStatutoryDeductionsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payslipstatutorydeductions_data(dto: PayslipStatutoryDeductionsCreateDTO) -> PayslipStatutoryDeductions:
        record = PayslipStatutoryDeductions(
            payslip_id=dto.payslip_id,
            component_id=dto.component_id,
            description=dto.description,
            amount_deducted=dto.amount_deducted,
            taxable_basis=dto.taxable_basis,
            rate_applied=dto.rate_applied
        )
        validate_record(record, required_fields=('payslip_id', 'component_id', 'description', 'amount_deducted', 'taxable_basis', 'rate_applied'), lengths={'description': 200}, minimums={'amount_deducted': 0.0, 'rate_applied': 0.0, 'taxable_basis': 0.0})
        return record

    def create_payslip_statutory_deductions(self, dto: PayslipStatutoryDeductionsCreateDTO) -> int:
        record = self._validate_payslipstatutorydeductions_data(dto)
        return self._repository.create(record)
    def get_payslip_statutory_deductions(self, record_id: int) -> Optional[PayslipStatutoryDeductionsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayslipStatutoryDeductionsResponseDTO.from_payslip_statutory_deductions(record)
    def get_all_payslip_statutory_deductions(self) -> List[PayslipStatutoryDeductionsResponseDTO]:
        return [PayslipStatutoryDeductionsResponseDTO.from_payslip_statutory_deductions(record) for record in self._repository.get_all()]
    def update_payslip_statutory_deductions(self, dto: PayslipStatutoryDeductionsUpdateDTO) -> bool:
        record = PayslipStatutoryDeductions(
            statutory_deduction_id=dto.statutory_deduction_id,
            payslip_id=dto.payslip_id,
            component_id=dto.component_id,
            description=dto.description,
            taxable_basis=dto.taxable_basis,
            rate_applied=dto.rate_applied,
            amount_deducted=dto.amount_deducted
        )
        validate_record(record, required_fields=('payslip_id', 'component_id', 'description', 'amount_deducted', 'taxable_basis', 'rate_applied'), lengths={'description': 200}, minimums={'amount_deducted': 0.0, 'rate_applied': 0.0, 'taxable_basis': 0.0})
        return self._repository.update(record)

    def delete_payslip_statutory_deductions(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
