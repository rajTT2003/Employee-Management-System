from typing import List, Optional

from src.services.validation import validate_record

from src.models.payroll.PayslipDeductions import PayslipDeductions
from src.repository.payroll.payslipDeductions_repository import PayslipDeductionsRepository
from src.dto.payroll.PayslipDeductions_dto import (
    PayslipDeductionsCreateDTO,
    PayslipDeductionsUpdateDTO,
    PayslipDeductionsResponseDTO
)


class PayslipDeductionsService:
    def __init__(self, repository: PayslipDeductionsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payslipdeductions_data(dto: PayslipDeductionsCreateDTO) -> PayslipDeductions:
        record = PayslipDeductions(
            payslip_id=dto.payslip_id,
            deduction_type_id=dto.deduction_type_id,
            description=dto.description,
            amount_deducted=dto.amount_deducted,
            employee_deduction_id=dto.employee_deduction_id
        )
        validate_record(record, required_fields=('payslip_id', 'deduction_type_id', 'description', 'amount_deducted'), lengths={'description': 200}, minimums={'amount_deducted': 0.0})
        return record

    def create_payslip_deductions(self, dto: PayslipDeductionsCreateDTO) -> int:
        record = self._validate_payslipdeductions_data(dto)
        return self._repository.create(record)
    def get_payslip_deductions(self, record_id: int) -> Optional[PayslipDeductionsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayslipDeductionsResponseDTO.from_payslip_deductions(record)
    def get_all_payslip_deductions(self) -> List[PayslipDeductionsResponseDTO]:
        return [PayslipDeductionsResponseDTO.from_payslip_deductions(record) for record in self._repository.get_all()]
    def update_payslip_deductions(self, dto: PayslipDeductionsUpdateDTO) -> bool:
        record = PayslipDeductions(
            slip_deduction_id=dto.slip_deduction_id,
            payslip_id=dto.payslip_id,
            employee_deduction_id=dto.employee_deduction_id,
            deduction_type_id=dto.deduction_type_id,
            description=dto.description,
            amount_deducted=dto.amount_deducted
        )
        validate_record(record, required_fields=('payslip_id', 'deduction_type_id', 'description', 'amount_deducted'), lengths={'description': 200}, minimums={'amount_deducted': 0.0})
        return self._repository.update(record)

    def delete_payslip_deductions(self, record_id: int) -> bool:
        return self._repository.delete(record_id)
